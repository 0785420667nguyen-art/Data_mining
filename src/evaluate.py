from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


class Evaluator:
    def evaluate(self, y_true, y_pred):
        accuracy = accuracy_score(y_true, y_pred)
        report = classification_report(y_true, y_pred, digits=4)
        matrix = confusion_matrix(y_true, y_pred)

        return accuracy, report, matrix

    def save_results(self, accuracy, report, matrix, save_path):
        with open(save_path, "w", encoding="utf-8") as file:
            file.write(f"Accuracy: {accuracy:.4f}\n\n")
            file.write("Classification Report:\n")
            file.write(report)
            file.write("\nConfusion Matrix:\n")
            file.write(str(matrix))