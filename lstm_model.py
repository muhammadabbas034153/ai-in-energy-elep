import torch
import torch.nn as nn

class SimpleLSTM(nn.Module):
    def __init__(self):
        super().__init__()
        self.lstm = nn.LSTM(input_size=1, hidden_size=50, num_layers=1, batch_first=True)
        self.linear = nn.Linear(50, 1)

    def forward(self, x):
        out, _ = self.lstm(x)
        return self.linear(out[:, -1, :])

# Just test if it runs
if __name__ == "__main__":
    model = SimpleLSTM()
    sample_input = torch.randn(1, 24, 1)  # Fake 24 hours of data
    output = model(sample_input)
    print("Tomorrow's prediction:", output.item(), "kW")