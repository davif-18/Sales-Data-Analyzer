import pathlib, pandas as pd

ROOT_DIR = pathlib.Path(__file__).parent.parent
PATH = ROOT_DIR / 'data' / 'sample_superstore.csv'

class ReceiveData():

    """ Esta classe vai receber os dados csv e usar 
    os métodos da biblioteca pandas para a leitura """

    @staticmethod
    def read_csv(path):
        if not path.exists():
            raise FileNotFoundError("Arquivo não encontrado.")
        
        df = pd.read_csv(path, encoding='Latin-1')
        return df


if __name__ == '__main__':

    reader = ReceiveData()
    df = reader.read_csv(PATH)


