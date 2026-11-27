import fs from 'node:fs';
import path from 'node:path';

const root = process.cwd();
const srcStatic = path.join(root, 'backend', 'static');
const outDir = path.join(root, 'public');
const outStatic = path.join(outDir, 'static');

fs.rmSync(outDir, { recursive: true, force: true });
fs.mkdirSync(outStatic, { recursive: true });
fs.cpSync(srcStatic, outStatic, { recursive: true });

console.log('Copied backend/static -> public/static');
