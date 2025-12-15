import nodemailer from 'nodemailer';
import dotenv from 'dotenv';

dotenv.config();

const transporter = nodemailer.createTransport({
service: 'gmail',
auth: {
    user: process.env.EMAIL_USER,
    pass: process.env.EMAIL_PASS
}
});

export async function sendEmail(to, pdfPath) {
await transporter.sendMail({
    from: `"Sistema PDFs" <${process.env.EMAIL_USER}>`,
    to,
    subject: 'Tu PDF encriptado',
    text: 'Adjunto encontrarás tu PDF encriptado.',
    attachments: [
    {
        filename: pdfPath,
        // Ruta del archivo PDF en el sistema
        path: pdfPath
    }
    ]
});
}
