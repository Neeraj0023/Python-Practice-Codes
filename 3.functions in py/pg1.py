#Q= WAF to print length of a list(list is the parameter)
def count_list (list):
    print(len(list))
a=["delhi","agra","noida"]
count_list(a)

#Q WAP to print factorial of a number
def cal_fact(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    print(fact)
cal_fact(5)