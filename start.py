import pandas

data = pandas.read_csv('MSFT.csv')

# Empty list to store cleaned values
cleaned = []

for x in data['Close/Last']:
    cleaned.append(float(x[1:]))   # remove '$' and convert to float

data['Close/Last'] = cleaned
print(data.info())

# test validation
# data['test_SMA'] = data['Close/Last'].rolling(window=5).mean()


def SMA(close,period):
    sma=[0,0,0,0]
    # hardcode blank data for sma calculation first

    sum=0
    j=0
    for i in range(len(close)):
        while j <= period:
            j=i+j
            sum+=close[j] 
            j+=1    
            if j == period:
                sma.append(sum/period)
                sum=0
                j=0  
                  
        print(i,j)
    return sma

data['custom_SMA']=SMA(data['Close/Last'],5) 

# print(data)