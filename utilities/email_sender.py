import os
import time
import base64
import yagmail
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


class Email:
    @staticmethod
    def chrome_to_pdf(html_file_path: str) -> bytes:
        """
        Author Name: Tejesh
        Method Name: chrome_to_pdf
        Method Description: Converts the HTML report into a PDF file using Headless Chrome
                            via the Chrome DevTools Protocol (CDP).
        Parameters:
                    html_file_path (str): The system path to the HTML report to be converted.
        Return Type: bytes (Returns the raw binary data of the generated PDF).
        """
        chrome_opts = Options()
        chrome_opts.add_argument("--headless=new")
        chrome_opts.add_argument("--disable-gpu")
        chrome_opts.add_argument("--no-sandbox")
        chrome_opts.add_argument("--allow-file-access-from-files")
        chrome_opts.add_argument("--enable-local-file-accesses")

        driver = webdriver.Chrome(options=chrome_opts)
        try:
            url = "file://" + os.path.abspath(html_file_path)
            driver.get(url)
            time.sleep(3.0)

            result = driver.execute_cdp_cmd("Page.printToPDF", {
                "printBackground": True,
                "paperWidth": 8.27,
                "paperHeight": 11.69,
                "scale": 0.8
            })
            return base64.b64decode(result["data"])
        finally:
            driver.quit()

    @staticmethod
    def send_pytest_report(sender_mail, pass_key, receiver_mail, report_path: str):
        """
        Author Name: Tejesh
        Method Name: send_pytest_report
        Method Description: Converts an HTML report to PDF and sends it as an email attachment
                            using yagmail and SMTP.
        Parameters:
                    sender_mail (str): The email address of the sender.
                    pass_key (str): The app password or credentials for the sender's email.
                    receiver_mail (str): The email address of the recipient.
                    report_path (str): The path to the pytest-generated HTML report.
        Return Type: None (Prints status messages to the console).
        """
        if not os.path.exists(report_path):
            print(f"[ERROR] HTML report not found at: {report_path}")
            return

        print(f"[DEBUG] Converting {report_path} to PDF...")
        pdf_bytes = Email.chrome_to_pdf(report_path)

        report_dir = os.path.dirname(report_path)
        pdf_filename = "Automation_Test_Report.pdf"
        pdf_path = os.path.join(report_dir, pdf_filename)

        with open(pdf_path, "wb") as f:
            f.write(pdf_bytes)

        try:
            yag = yagmail.SMTP(user=sender_mail, password=pass_key, host='smtp.gmail.com', port=2525)

            yag.send(
                to=receiver_mail,
                subject='Pytest Automation Status Report',
                contents="Please find the attached PDF of the latest Pytest execution results.",
                attachments=[pdf_path]
            )
            print(f"[SUCCESS] Email sent to {receiver_mail} with {pdf_filename}")
        except Exception as e:
            print(f"[ERROR] Failed to send email: {e}")
