# n=input()
# total=0
# lst=[]
# for i in n:
#     a=int(i)
#     total +=a
# print(total)
# n=int(input())
# lst=[]
# Sum=0
# mini=100
# max=-100
# for i in range(n):
#     x=int(input())
#     lst.sppend(i)
#     Sum+=x
#     avg=Sum/i+1
#     if mini>x:
#         mini = x
# x=print("Hello")
# print(x)





n = int(input())
grid = []
for i in range(n):
    row= list(map(int, input().split()))
    grid.append(row)

row_lst = []
col_lst=[]

# Read n rows. Convert each piece to an integer and append each complete row.

for r in range(n):
    row_total=0,col_total=0
    for c in range(n):
        row_total += grid[r][c]
        row_lst.append(row_total)
        
        col_total += grid[c][r]
        col_lst.append(col_lst)

dia_total=[]
for c in range(n):
    dia_total.append(grid[c][c])

print("Main diagonal:")
print(dia_total[0])

print("Balance:")
for i in range(n):
    print(row_lst[i]-col_lst[i])







# Store and print row sums, then store and print column sums.
# Print the main-diagonal sum, then each row sum minus its matching column sum.
# Match the output headings and line breaks exactly.