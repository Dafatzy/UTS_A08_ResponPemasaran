from sklearn.metrics import ConfusionMatrixDisplay
def matrix(y,p,threshold):
    return ConfusionMatrixDisplay.from_predictions(y,p>=threshold,display_labels=["Tidak","Ya"],cmap="Blues")
