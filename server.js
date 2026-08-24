const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const port = process.env.PORT || '8005';

function getPythonCommand() {
  const venvLinux = path.join(__dirname, '.venv', 'bin', 'python');
  const venvWin = path.join(__dirname, '.venv', 'Scripts', 'python.exe');

  if (fs.existsSync(venvLinux)) return venvLinux;
  if (fs.existsSync(venvWin)) return venvWin;

  return process.platform === 'win32' ? 'py -3.11' : 'python3';
}

const pythonCmd = getPythonCommand();
console.log(`[SkyGuardian] Launching backend on port ${port} using: ${pythonCmd}...`);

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
