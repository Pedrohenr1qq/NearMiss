import numpy as np
from dataloader import DataLoader
from preprocessor import Preprocessor
from nearmiss import NearMissResampler

def main():
    dataset_path = "/home/pedro/Desktop/BICT/5_periodo/AI/NearMiss/dataset/bank/bank.csv"
    
    # 1. Carregamento
    loader = DataLoader(delimiter=';')
    try:
        raw_data, _ = loader.load(dataset_path)
    except FileNotFoundError as e:
        print(e)
        return

    # 2. Pré-processamento
    preprocessor = Preprocessor()
    X, y = preprocessor.transform(raw_data)
    
    classes, counts = np.unique(y, return_counts=True)
    print(f"\nDistribuição Original: {dict(zip(classes, counts))}")

    # 3. Execução das versões do NearMiss
    for version in [1, 2, 3]:
        print(f"\n--- Iniciando NearMiss V{version} ---")
        resampler = NearMissResampler(version=version, n_neighbors=3)
        X_res, y_res = resampler.resample(X, y)
        
        res_classes, res_counts = np.unique(y_res, return_counts=True)
        print(f"Distribuição Resultante (V{version}): {dict(zip(res_classes, res_counts))}")

if __name__ == "__main__":
    main()
