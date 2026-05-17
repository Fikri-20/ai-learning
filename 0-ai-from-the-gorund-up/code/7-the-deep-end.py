import torch
import torch.nn as nn
import torch.optim as optim 
from torchvision import datasets, transforms
from torch.utils.data import DataLoader

batch_size  = 64
learning_rate = 0.001 
epochs = 5 

transformer = transforms.ToTensor() 

train_dataset = datasets.MNIST(root='./data', train=True, download=True, transform=transformer)
test_dataset = datasets.MNIST(root='./data', train=False, download=True, transform=transformer)

train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True) 
test_loader= DataLoader(test_dataset, batch_size=batch_size, shuffle=False) 


class CNN (nn.Module): 
    def __init__(self):
        super().__init__() 
        self.conv1 = nn.Conv2d(in_channels=1, out_channels=32, kernel_size=3)
        self.conv2 = nn.Conv2d(in_channels=32, out_channels=64, kernel_size=3)

        self.pool = nn.MaxPool2d(kernel_size=2)
        self.fc1 = nn.Linear(1600, 128)
        self.fc2 = nn.Linear(128, 10)

    def forward(self, x): 
        x = self.conv1(x) 
        x = torch.relu(x)
        
        x = self.pool(x) 
        x = torch.relu(self.conv2(x))
        x = self.pool(x)

        x = x.view(x.size(0), -1)
        x = torch.relu(self.fc1(x))
        x = self.fc2(x)
        
        return x

model = CNN() 
criterion = nn.CrossEntropyLoss() 
optimizer = optim.Adam(model.parameters(), lr=learning_rate)

for epoch in range(epochs):
    for images, labels in train_loader: 
        optimizer.zero_grad() 
        outputs = model(images) 
        loss = criterion(outputs, labels)
        loss.backward() 
        optimizer.step()
    
    print(f'Epoch {epoch+1}/{epochs}, Loss: {loss.item():.4f}')

correct = 0 
total = 0 
for images, labels in test_loader: 
    outputs = model(images)
    _, predicted = torch.max(outputs, 1)
    total += labels.size(0) 
    correct += (predicted == labels).sum().item()
print(f'Accuracy: {100 * correct / total: .2f}%')

