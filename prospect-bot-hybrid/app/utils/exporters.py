import csv

def export_messages_csv(path: str, data: list[tuple]):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['lead_id','empresa','canal','mensagem','status'])
        for row in data:
            writer.writerow(row)
