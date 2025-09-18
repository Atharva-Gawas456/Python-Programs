import numpy as np

class Perceptron:
    def __init__(self, input_size, learning_rate=0.1, epochs=100):
        self.weights = np.random.randn(input_size)
        self.bias = np.random.randn()
        self.learning_rate = learning_rate
        self.epochs = epochs
    
    def sigmoid(self, x):
        return 1 / (1 + np.exp(-x))
    
    def predict(self, inputs):
        # Linear combination
        linear_output = np.dot(inputs, self.weights) + self.bias
        # Activation function (sigmoid)
        return self.sigmoid(linear_output)
    
    def train(self, X, y):
        for epoch in range(self.epochs):
            total_error = 0
            for inputs, target in zip(X, y):
                # Forward pass
                prediction = self.predict(inputs)
                
                # Calculate error
                error = target - prediction
                total_error += abs(error)
                
                # Update weights and bias
                self.weights += self.learning_rate * error * inputs
                self.bias += self.learning_rate * error
            
            # Print progress
            if epoch % 10 == 0:
                print(f"Epoch {epoch}, Total Error: {total_error:.4f}")
    
    def classify(self, inputs, threshold=0.5):
        prediction = self.predict(inputs)
        return "Even" if prediction > threshold else "Odd"

def ascii_to_binary(ascii_char):
    """Convert ASCII character to 7-bit binary representation"""
    ascii_value = ord(ascii_char)
    return [int(bit) for bit in format(ascii_value, '07b')]

def prepare_training_data():
    """Prepare training data for ASCII digits 0-9"""
    X = []  # Input features (7-bit binary representations)
    y = []  # Target outputs (1 for even, 0 for odd)
    
    digits = '0123456789'
    
    for digit in digits:
        # Convert ASCII digit to 7-bit binary
        binary_rep = ascii_to_binary(digit)
        X.append(binary_rep)
        
        # Determine if even (1) or odd (0)
        numeric_value = int(digit)
        y.append(1 if numeric_value % 2 == 0 else 0)
    
    return np.array(X), np.array(y)

def test_perceptron(perceptron):
    """Test the trained perceptron on all digits"""
    print("\nTesting the trained perceptron:")
    print("-" * 40)
    
    digits = '0123456789'
    
    for digit in digits:
        binary_rep = ascii_to_binary(digit)
        numeric_value = int(digit)
        actual_label = "Even" if numeric_value % 2 == 0 else "Odd"
        
        prediction = perceptron.classify(binary_rep)
        
        print(f"Digit '{digit}' ({numeric_value}):")
        print(f"  ASCII Binary: {binary_rep}")
        print(f"  Actual: {actual_label}")
        print(f"  Predicted: {prediction}")
        print(f"  Confidence: {perceptron.predict(binary_rep):.4f}")
        print()

def main():
    # Prepare training data
    X, y = prepare_training_data()
    
    print("Training Data:")
    print("Digit | ASCII Binary      | Target")
    print("-" * 35)
    for i, (inputs, target) in enumerate(zip(X, y)):
        print(f"  {i}   | {inputs} | {target} ({'Even' if target == 1 else 'Odd'})")
    
    # Create and train perceptron
    input_size = 7  # 7 bits for ASCII representation
    perceptron = Perceptron(input_size, learning_rate=0.1, epochs=100)
    
    print("\nTraining the perceptron...")
    perceptron.train(X, y)
    
    # Test the perceptron
    test_perceptron(perceptron)
    
    # Interactive testing
    print("Interactive Testing:")
    print("Enter digits (0-9) to test, or 'quit' to exit")
    
    while True:
        user_input = input("\nEnter a digit (0-9): ").strip()
        
        if user_input.lower() == 'quit':
            break
        
        if user_input not in '0123456789' or len(user_input) != 1:
            print("Please enter a single digit between 0 and 9")
            continue
        
        binary_rep = ascii_to_binary(user_input)
        numeric_value = int(user_input)
        actual_label = "Even" if numeric_value % 2 == 0 else "Odd"
        
        prediction = perceptron.classify(binary_rep)
        confidence = perceptron.predict(binary_rep)
        
        print(f"Digit: {user_input}")
        print(f"ASCII Binary: {binary_rep}")
        print(f"Actual: {actual_label}")
        print(f"Predicted: {prediction}")
        print(f"Confidence: {confidence:.4f}")
        
        if (prediction == "Even" and actual_label == "Even") or \
           (prediction == "Odd" and actual_label == "Odd"):
            print("✓ Correct prediction!")
        else:
            print("✗ Incorrect prediction!")

if __name__ == "__main__":
    main()