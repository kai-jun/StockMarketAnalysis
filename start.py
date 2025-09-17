import pandas

data = pandas.read_csv('MSFT.csv')

# Empty list to store cleaned values
cleaned = []

for x in data['Close/Last']:
    cleaned.append(float(x[1:]))   # remove '$' and convert to float

data['Close/Last'] = cleaned
print(data.info())

# 5-days SMA
data['SMA'] = data['Close/Last'].rolling(window=5).mean()
print(data) 
