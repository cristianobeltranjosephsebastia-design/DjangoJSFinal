import PDFDocument from 'pdfkit';
import fs from 'fs';

export function generateUserPDF(user) {
    // Retorna una Promesa para saber cuándo el archivo PDF terminó de generarse
return new Promise((resolve) => {
    const fileName = `user_${user.id}_protected.pdf`;

    // Crea una nueva instancia del documento PDF
    // Se configuran contraseñas y permisos para proteger el archivo
    const doc = new PDFDocument({
    userPassword: user.pdf_password,
    ownerPassword: user.pdf_password,
    permissions: {
        printing: 'highResolution',
        modifying: false,
        copying: false,
        annotating: false
    }
    });

    const stream = fs.createWriteStream(fileName);
    doc.pipe(stream);
    // Agrega la información del usuario al PDF
    doc.fontSize(18).text('User Information\n\n');
    doc.fontSize(12).text(`ID: ${user.id}`);
    doc.text(`Name: ${user.name}`);
    doc.text(`Email: ${user.email}`);

    doc.end();

    stream.on('finish', () => resolve(fileName));
});
}
