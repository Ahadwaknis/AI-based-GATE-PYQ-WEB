const express = require('express');
const path = require('path');
const fs = require('fs');
const { PDFDocument, rgb, degrees } = require('pdf-lib');

const app = express();
const PORT = 3000;

// Serve static frontend files (HTML, CSS, JS)
app.use(express.static('public'));

// Serve index.html
app.get('/', (req, res) => {
  res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

// Serve watermarked PDF
app.get('/get-pdf', async (req, res) => {
  const file = req.query.file;
  if (!file) return res.status(400).send('No file specified');

  const filePath = path.join(__dirname, 'notes', `${file}.pdf`);
  if (!fs.existsSync(filePath)) return res.status(404).send('PDF not found');

  try {
    const pdfBytes = fs.readFileSync(filePath);
    const pdfDoc = await PDFDocument.load(pdfBytes);
    const pages = pdfDoc.getPages();

    const watermark = 'User: Anonymous'; // You can customize this

    for (const page of pages) {
      page.drawText(watermark, {
        x: 60,
        y: 60,
        size: 30,
        opacity: 0.25,
        rotate: degrees(45),
        color: rgb(1, 0, 0),
      });
    }

    const watermarkedBytes = await pdfDoc.save();

    res.setHeader('Content-Type', 'application/pdf');
    res.send(Buffer.from(watermarkedBytes));
  } catch (err) {
    console.error(err);
    res.status(500).send('Error generating PDF');
  }
});

// Start the server
app.listen(PORT, () => {
  console.log(`🚀 Server running at http://localhost:${PORT}`);
});
