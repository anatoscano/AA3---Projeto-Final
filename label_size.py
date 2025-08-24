import os

def resize_yolo_labels(input_dir, output_dir, target_width=169, target_height=200):
    os.makedirs(output_dir, exist_ok=True)

    for filename in os.listdir(input_dir):
        if filename.endswith(".txt"):
            input_path = os.path.join(input_dir, filename)
            output_path = os.path.join(output_dir, filename)

            new_annotations = []

            with open(input_path, 'r') as file:
                lines = file.readlines()

                for line in lines:
                    parts = line.strip().split()

                    if len(parts) < 5:
                        continue  # Pular linhas inválidas

                    class_id = 2
                    x_center, y_center, width, height = map(float, parts[1:5])

                    # Redimensiona os valores mantendo a normalização
                    x_center_resized = x_center * (target_width / 1.0)
                    y_center_resized = y_center * (target_height / 1.0)
                    width_resized = width * (target_width / 1.0)
                    height_resized = height * (target_height / 1.0)

                    new_annotations.append(f"{class_id} {x_center_resized:.6f} {y_center_resized:.6f} {width_resized:.6f} {height_resized:.6f}")

            # Salvar as novas anotações no output
            if new_annotations:
                with open(output_path, 'w') as output_file:
                    output_file.write("\n".join(new_annotations))
                print(f"Arquivo processado: {output_path}")


# Defina os diretórios de entrada e saída
input_directory = "D:/Ambiente 2025/AAIII_damien/NEWDATA/labels_maligno"
output_directory = "D:/Ambiente 2025/AAIII_damien/NEWDATA/labels_maligno_new"

resize_yolo_labels(input_directory, output_directory)
