#!/usr/bin/env node
const { spawn, execSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const port = process.env.PORT || '8005';

function getPythonCommand() {
  const venvLinux = path.join(__dirname, '.venv', 'bin', 'python');
  const venvWin = path.join(__dirname, '.venv', 'Scripts', 'python.exe');

  if (fs.existsSync(venvLinux)) return venvLinux;
  if (fs.existsSync(venvWin)) return venvWin;

  if (process.platform === 'win32') return 'py -3.11';
  
  // Test python3 vs python on Linux
  try {
    execSync('python3 --version', { stdio: 'ignore' });
    return 'python3';
  } catch {
    return 'python';
  }
}

const pythonCmd = getPythonCommand();
console.log(`[SkyGuardian] Python binary detected: ${pythonCmd}`);

// Ensure dependencies are installed if missing
try {
  console.log('[SkyGuardian] Checking dependencies...');
  execSync(`${pythonCmd} -c "import fastapi, uvicorn, sqlalchemy"`, { cwd: __dirname, stdio: 'ignore' });
  console.log('[SkyGuardian] Dependencies verified.');
} catch (e) {
  console.log('[SkyGuardian] Installing missing dependencies from requirements.txt...');
  try {
    execSync(`${pythonCmd} -m pip install -r requirements.txt`, { cwd: __dirname, stdio: 'inherit' });
    console.log('[SkyGuardian] Dependencies installed successfully.');
  } catch (installErr) {
    console.warn('[SkyGuardian] Warning: Pip install returned an error, attempting to proceed anyway...', installErr.message);
  }
}

// Ensure database is initialized/seeded
try {
  console.log('[SkyGuardian] Running database seed...');
  execSync(`${pythonCmd} -m app.seed.seed`, {
    cwd: __dirname,
    env: { ...process.env, PYTHONPATH: __dirname },
    stdio: 'ignore'
  });
  console.log('[SkyGuardian] Database seed ready.');
} catch (seedErr) {
  console.log('[SkyGuardian] Database seed notice:', seedErr.message);
}

console.log(`[SkyGuardian] Launching FastAPI uvicorn server on port ${port}...`);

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
  console.error('[SkyGuardian] Failed to start backend process:', err);
  process.exit(1);
});

server.on('exit', (code) => {
  console.log(`[SkyGuardian] Backend process exited with code ${code}`);
  process.exit(code || 0);
});
