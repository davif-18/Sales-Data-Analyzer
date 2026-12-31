import pandas as pd, numpy as np, datetime, collections

class DataStructure:

    """ Esta classe vai receber o DataFrame do pandas e fazer 
    uma análise inicial das características do .csv. 
    
    O que servirá para uma reutilização dessa ferramenta.
    Mas como o escopo da aplicação não gira em torno dessa 
    skill, essa classe será usada apenas para entender a
    estrutura do DataFrame. """
        
    @staticmethod
    def inspect_data(data: pd.DataFrame):
        report = {
            'rows': data.shape[0], 
            'columns': data.shape[1],
            'missing_values': data.isnull().sum(),
            'duplicated_values': data.duplicated().sum(),
            'data_types': data.dtypes.astype(str).to_dict()
        }
        return report

class Order_Date_Analysis:

    """ Essa classe vai analisar a coluna "Order Date" de
    sample_superstore.csv """
    
    @staticmethod
    def extract_order_years(data: pd.DataFrame):

        """ Este método vai extrair os valores da coluna no dataframe 
        e separá-los por ano em um defaultdict """

        dict_of_years = collections.defaultdict(list)
        collumn = data['Order Date']
        for date in collumn:
            dt = datetime.date.strptime(date, '%m/%d/%Y')
            year = dt.year
            dict_of_years[year].append(date)
        return dict_of_years
    
    @staticmethod
    def extract_order_months(data: pd.DataFrame):

        """ Este método vai extrair os valores da coluna no dataframe 
        e separá-los por mês em um defaultdict """

        dict_of_months = collections.defaultdict(list)
        collumn = data['Order Date']
        for date in collumn:
            dt = datetime.date.strptime(date, '%m/%d/%Y')
            month = dt.month
            dict_of_months[month].append(date)
        return dict_of_months
    
    @staticmethod
    def sum_defaultdict(data: collections.defaultdict):

        """ Este método vai fazer o cálculo na quantidade elementos dentro 
        de um         defaultdict fornecido como parametro para o método. Nesse sentido, ele poderá
        tanto ser usado com os dados de years quanto com os dados de months. """
        sum_years_dict = collections.defaultdict(int)
        for year, date_list in data.items():
            sum_years_dict[year] = len(date_list)
        return sum_years_dict

class Ship_Date_Analysis:

    """ Essa classe vai análisar agora as datas de envio
    dos produtos comprados'"""

class Ship_Mode_Analysis:

    """ Essa classe vai análisar agora os modos de envio
    dos produtos comprados que foram escolhidos pelos
    clientes """

class Target_Audience_Country_Analysis:

    """ Essa classe vai análisar os países que compraram
    os produtos. """

class Target_Audience_City_Analysis:

    """ Essa classe vai análisar as cidades que compraram
    os produtos. """

class Target_Audience_State_Analysis:

    """ Essa classe vai análisar os estados que compraram
    os produtos. """

class Product_Analysis:

    """ Essa classe vai análisar tudo dos produtos que compraram
    os produtos. """

    # Categoria, nome, quantidade etc.