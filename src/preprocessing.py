import pandas as pd
import src

# Funções responsáveis por carregar os dados antigos e limpá-los
def load_data(path: str) -> pd.DataFrame:
    '''
    Função responsável por carregar os dados e transformá-los
    no formato pd.Datafrae

    Parâmetros:
        path: Caminho do arquivo

    Retorna:
        pd.DataFrame: Dataset carregado
    '''

    df = pd.read_csv(path)
    return df

def drop_metadata(df: pd.DataFrame) -> pd.DataFrame:
    '''
    Função responsável por remover as colunas de metadados,
    que não tem nenhuma informação relevante para o modelo.

    Parâmetros:
        df: Variável na qual o dataframe está armazenado
    
    Retorna:
        pd.DataFrame: Dataframe com as colunas sem informação removidas
    '''
    metadata = ['objid', 'ra', 'dec', 'run', 'rerun',
            'camcol', 'field', 'plate', 'mjd', 'fiberid']
    if metadata in df.columns:
        no_metadata = df.drop(metadata, axis=1)
        return no_metadata
    else:
        raise('Colunas não encontradas. Certifique-se dos nomes')
        

def filter_outliers(df: pd.DataFrame) -> pd.DataFrame:
    '''
    Função responsável por remover os outliers do conjunto.

    Parâmetros:
        df: Variável na qual o dataframe está armazenado

    Retorna:
        pd.DataFrame: Dataframe sem as linhas com valores distoantes
    '''
    pass

def create_physics_features(df: pd.DataFrame) -> pd.DataFrame:
    '''
    '''
    pass

def run_pipeline(input_path: str, output_path: str = src.processed):
    '''
    '''
    df = (load_data(input_path)
          .pipe(drop_metadata)
          .pipe(filter_outliers)
          .pipe(create_physics_features))
    
    df.to_csv(output_path, index=False)

if __name__ == '__main__':
    run_pipeline(input_path=src.raw, output_path=src.processed)