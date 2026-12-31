import { mkdir, copyFile } from 'node:fs/promises';
await mkdir('dist', { recursive: true });
for (const file of ['index.html', 'styles.css', 'theme-init.js', 'app.js', 'favicon.svg', 'profile-illustration.png', 'Aditya-Sinha_Resume.pdf']) await copyFile(file, `dist/${file}`);
console.log('Built static website in dist/');
