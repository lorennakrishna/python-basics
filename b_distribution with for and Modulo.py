'''Batch Distribution with for and Modulo
You will process 20 records and need to distribute them into 5 batches (0 to 4), using the remainder 
of the record number divided by 5.
Use a for loop to go through numbers 1 to 20.
For each i, calculate batch = i % 5 and print:
"Record: <i> | Batch: <batch>".
Real-world connection: This is used for data partitioning or parallel processing.

'''

for i in range (1,21):
    #print(i)
    bath = i % 5
    print("Record: ", i, f" | Batch: {bath}")