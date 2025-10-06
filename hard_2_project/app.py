from pipeline import train_model, predict

if __name__ == "__main__":
    print("Starting training process...")
    train_model()

    print("\nMaking a prediction...")
    sample = [5.1, 3.5, 1.4, 0.2]
    predict(sample)

    print("\nDone!")
