#!/usr/bin/env node
const { spawn, execSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const port = process.env.PORT || '8005';

function getPythonCommand() {
  const isWin = process.platform === 'win32';
  
  if (isWin) {
    const venvWin = path.join(__dirname, '.venv', 'Scripts', 'python.exe');
    if (fs.existsSync(venvWin)) return `"${venvWin}"`;
    return 'py -3.11';
  } else {
    const venvLinux = path.join(__dirname, '.venv', 'bin', 'python');
    if (fs.existsSync(venvLinux)) return venvLinux;
    
    try {
      execSync('python3 --version', { stdio: 'ignore' });
      return 'python3';
    } catch {
      return 'python';
    }
  }
}

const pythonCmd = getPythonCommand();
const isLinux = process.platform !== 'win32';
const pipFlag = isLinux ? '--break-system-packages' : '';
console.log(`[SkyGuardian] Python interpreter: ${pythonCmd}`);

// Resolve requirements.txt location
let reqPath = path.join(__dirname, 'requirements.txt');
if (!fs.existsSync(reqPath)) {
  const rootReq = path.join(__dirname, '..', 'requirements.txt');
  if (fs.existsSync(rootReq)) {
    reqPath = rootReq;
  }
}

// Ensure dependencies are installed
try {
  console.log('[SkyGuardian] Verifying Python packages...');
  execSync(`${pythonCmd} -c "import fastapi, uvicorn, sqlalchemy, aiosqlite, pydantic, pydantic_settings, websockets"`, { cwd: __dirname, stdio: 'ignore' });
  console.log('[SkyGuardian] All Python dependencies are present.');
} catch (e) {
  console.log('[SkyGuardian] Installing missing Python packages...');
  try {
    if (fs.existsSync(reqPath)) {
      console.log(`[SkyGuardian] Installing from ${reqPath}...`);
      execSync(`${pythonCmd} -m pip install ${pipFlag} -r "${reqPath}"`, { cwd: __dirname, stdio: 'inherit' });
    } else {
      console.log('[SkyGuardian] Installing direct core packages...');
      execSync(`${pythonCmd} -m pip install ${pipFlag} "fastapi>=0.110.0" "uvicorn[standard]>=0.28.0" "sqlalchemy>=2.0.25" "aiosqlite>=0.19.0" "pydantic>=2.6.0" "pydantic-settings>=2.2.0" "websockets>=12.0" "python-multipart>=0.0.9"`, { cwd: __dirname, stdio: 'inherit' });
    }
    console.log('[SkyGuardian] Dependencies successfully installed.');
  } catch (installErr) {
    console.warn('[SkyGuardian] Pip install notice:', installErr.message);
  }
}

// Ensure database is seeded
try {
  console.log('[SkyGuardian] Initializing database seed...');
  execSync(`${pythonCmd} -m app.seed.seed`, {
    cwd: __dirname,
    env: { ...process.env, PYTHONPATH: __dirname },
    stdio: 'ignore'
  });
  console.log('[SkyGuardian] Database ready.');
} catch (seedErr) {
  console.log('[SkyGuardian] Database notice:', seedErr.message);
}

console.log(`[SkyGuardian] Starting FastAPI uvicorn server on port ${port}...`);

const env = {
  ...process.env,
  PYTHONPATH: __dirname + (process.env.PYTHONPATH ? path.delimiter + process.env.PYTHONPATH : ''),
};

const fullCmd = `${pythonCmd} -m uvicorn app.main:app --host 0.0.0.0 --port ${port}`;

const server = spawn(fullCmd, {
  cwd: __dirname,
  env,
  stdio: 'inherit',
  shell: true,
});

server.on('error', (err) => {
  console.error('[SkyGuardian] Failed to start backend server:', err);
  process.exit(1);
});

server.on('exit', (code) => {
  console.log(`[SkyGuardian] Backend process terminated with code ${code}`);
  process.exit(code || 0);
});
