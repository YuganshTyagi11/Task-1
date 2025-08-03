from flask import Flask, render_template, request, redirect, url_for, send_file, flash
import os
import requests
from io import BytesIO
from scraper import fetch_case
from db import init_db, log_query

app = Flask(__name__, template_folder='templates')
app.secret_key = os.environ.get('FLASK_SECRET', 'dev-secret')

# Ensure DB exists
init_db()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        case_type = request.form.get('case_type')
        case_number = request.form.get('case_number')
        filing_year = request.form.get('filing_year')

        if not (case_type and case_number and filing_year):
            flash('All fields are required.', 'warning')
            return redirect(url_for('index'))

        try:
            metadata, raw_html = fetch_case(case_type, case_number, filing_year)
            log_query(case_type, case_number, filing_year, raw_html)
        except Exception as e:
            flash(f'Error fetching case: {e}', 'danger')
            return redirect(url_for('index'))

        return render_template('result.html',
                               case_type=case_type,
                               case_number=case_number,
                               filing_year=filing_year,
                               metadata=metadata)
    return render_template('index.html')

@app.route('/download')
def download_pdf():
    pdf_url = request.args.get('url')
    if not pdf_url:
        flash('No PDF URL provided.', 'warning')
        return redirect(url_for('index'))

    try:
        resp = requests.get(pdf_url, timeout=15)
        resp.raise_for_status()
    except Exception as e:
        flash(f'Failed to download PDF: {e}', 'danger')
        return redirect(url_for('index'))

    filename = pdf_url.split('/')[-1] or 'order.pdf'
    return send_file(BytesIO(resp.content),
                     download_name=filename,
                     as_attachment=True,
                     mimetype='application/pdf')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
