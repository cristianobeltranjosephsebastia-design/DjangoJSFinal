import { getUsers } from './query/users.js';
import { generateUserPDF } from './services/pdf.service.js';
import { sendEmail } from './services/email.service.js';

export async function runApp() {
    // Obtiene todos los usuarios desde la base de datos
const users = await getUsers();

for (const user of users) {
    
    // Genera un PDF para el usuario actual
    // El PDF se guarda en una ubicación definida por el nombre generado
    const pdfPath = await generateUserPDF(user);

    await sendEmail(user.email, pdfPath);
    //Mensaje por consola
    console.log(`📧 PDF protegido enviado a ${user.email}`);
}
}
