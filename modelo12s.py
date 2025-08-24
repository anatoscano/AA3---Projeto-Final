from ultralytics import YOLO
import pandas as pd
import os

def treinar_yolo():
    model = YOLO("yolo12s.pt")

    try:
        results = model.train(
            data="C:/Users/anato/OneDrive - Ensino Lusófona/Universidade/6º semestre/Aprendizagem Automatizada III/Projeto Final/Modelo_Novo2/AAIII_damien/dataset/dataset.yaml",
            epochs=100,
            patience=20,
            imgsz=224,
            batch=16,
            device="cpu",  # Ou "cuda" se você tiver GPU disponível
            weight_decay=0.001,
            hsv_h=0.015,
            hsv_s=0.7,
            hsv_v=0.4,
            degrees=5.0,
            mosaic=1.0,
            mixup=0.1,
            box=0.05,
            conf=0.25,
            iou=0.45,
            optimizer="Adam",
            lr0=0.001,
            lrf=0.01,
            val=True,
            plots=True,
            project="runs_modeloYOLO12s/segment",
            name="cancer_detect_model_eq"
        )

        if hasattr(results, "results_dict"):
            metricas = []
            train_loss = results.results_dict.get("train/loss", [])
            val_loss = results.results_dict.get("val/loss", [])
            map50 = results.results_dict.get("metrics/mAP_50", [])
            map50_95 = results.results_dict.get("metrics/mAP_50-95", [])

            for i in range(max(len(train_loss), len(val_loss), len(map50), len(map50_95))):
                metricas.append({
                    "epoch": i + 1,
                    "train_loss": train_loss[i] if i < len(train_loss) else None,
                    "val_loss": val_loss[i] if i < len(val_loss) else None,
                    "mAP50": map50[i] if i < len(map50) else None,
                    "mAP50-95": map50_95[i] if i < len(map50_95) else None
                })

            df = pd.DataFrame(metricas)
            os.makedirs("runs_modeloYOLO12s/segment", exist_ok=True)  # Cria o diretório se não existir
            df.to_csv("runs_modeloYOLO12s/segment/metricas_treinoyolo12s.csv", index=False)
            print("Métricas salvas em 'metricas_treinoyolo12s.csv'")

    except Exception as e:
        print(f"Erro durante o treinamento: {e}")
        return None

    return model

def avaliar_modelo(model):
    if model is None:
        print("Modelo não treinado. Não é possível avaliar.")
        return None

    try:
        results = model.val(data="C:/Users/anato/OneDrive - Ensino Lusófona/Universidade/6º semestre/Aprendizagem Automatizada III/Projeto Final/Modelo_Novo2/AAIII_damien/dataset/dataset.yaml", imgsz=224)  # Caminho absoluto
        print("\nAvaliação Concluída:")

        if hasattr(results, 'box'):
            print("mAP50:", results.box.map50)
            print("mAP50-95:", results.box.map)
        elif hasattr(results, 'seg'):
            print("mAP50:", results.seg.map50)
            print("mAP50-95:", results.seg.map)
        else:
            print("Erro: Não foi possível encontrar métricas.")

        return results
    except Exception as e:
        print(f"Erro durante a avaliação: {e}")
        return None

def predizer(model, image_path="C:/Users/anato/OneDrive - Ensino Lusófona/Universidade/6º semestre/Aprendizagem Automatizada III/Projeto Final/Modelo_Novo2/AAIII_damien/labels_images/val"):
    if model is None:
        print("Modelo não treinado. Não é possível fazer predições.")
        return None

    try:
        results = model.predict(
            source=image_path,
            imgsz=224,
            save=True,
            project="runs_modeloYOLO12s/predict",
            name="cancer_predict_eq"
        )
        return results
    except Exception as e:
        print(f"Erro durante a predição: {e}")
        return None

def exportar_modelo(model, format="onnx"):
    if model is None:
        print("Modelo não treinado. Não é possível exportar.")
        return

    try:
        model.export(format=format)
        print(f"Modelo exportado para {format} com sucesso!")
    except Exception as e:
        print(f"Erro durante a exportação: {e}")

def main():
    model = treinar_yolo()
    if model is None:
        print("Treino falhou.")
        return

    print("Treino concluído!")

    avaliacao = avaliar_modelo(model)
    if avaliacao is None:
        print("Avaliação falhou.")
        return

    predicoes = predizer(model)
    if predicoes is None:
        print("Predições falharam.")
        return

    print("Predições feitas com sucesso!")

    exportar_modelo(model)

if __name__ == "__main__":
    main()
