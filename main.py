import os
from utils.whatsapp_sender import send_whatsapp_message
from utils.report_generator import generate_pdf_report
from utils.logger import write_log
from utils.extractor import extract_text
from utils.classifier import classify_document
from utils.output_writer import save_results

PDF_FOLDER = "input_pdfs"

results = []

for file in os.listdir(PDF_FOLDER):

    if file.endswith(".pdf"):

        pdf_path = os.path.join(PDF_FOLDER, file)

        print(f"\nProcessing: {file}")

        try:

            text = extract_text(pdf_path)

            if text:

                category, confidence = classify_document(text)

                print(f"Category: {category} ({confidence}%)")

                write_log(f"{file} -> {category}")

                results.append({
                    "File Name": file,
                    "Category": category,
                    "Confidence": f"{confidence}%"
                })

            else:

                print("No text extracted.")

        except Exception as e:

            print(f"Error processing {file}: {e}")

            write_log(f"ERROR - {file}: {e}")

            continue

save_results(results)

generate_pdf_report(results)

send_whatsapp_message()