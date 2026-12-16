import json
from pathlib import Path


def update_data_path():
    folder = Path(__file__).resolve().parent
    model_path = folder / 'RetailIntelligence.SemanticModel' / 'model.bim'
    with open(model_path, encoding='utf-8') as file:
        model = json.load(file)

    for table in model['model']['tables']:
        csv_path = folder / 'data' / (table['name'] + '.csv')
        if not csv_path.exists():
            raise FileNotFoundError(csv_path)
        expression = table['partitions'][0]['source']['expression']
        path = str(csv_path).replace('"', '""')
        expression[1] = '    Source = Csv.Document(File.Contents("' + path + '"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),'

    with open(model_path, 'w', encoding='utf-8') as file:
        json.dump(model, file, indent=2)
    print('Power BI data paths updated')


if __name__ == '__main__':
    update_data_path()
