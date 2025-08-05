from flask import Flask, request, send_file
import subprocess
import tempfile
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "Word to PDF Converter is running!"

@app.route('/convert', methods=['POST'])
def convert():
    # Get the uploaded file
    file = request.files['file']

    # Save it temporarily
    temp_dir = tempfile.mkdtemp()
    input_path = os.path.join(temp_dir, 'input.docx')
    file.save(input_path)

    # Convert to PDF
    subprocess.run(['libreoffice', '--headless', '--convert-to', 'pdf', '--outdir', temp_dir, input_path])

    # Send back the PDF
    pdf_path = os.path.join(temp_dir, 'input.pdf')
    return send_file(pdf_path, as_attachment=True, download_name='converted.pdf')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
