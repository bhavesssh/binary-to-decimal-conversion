def convert_binary_to_decimal(binary_str:str)->int:
    if len(binary_str)==0:
        raise valueError("length of binary string is zero hence cananot covert into decimal")
    decimal_val = 0
    for char in binary_str:
        if char not in "01":
            raise valueError("we can not convert  because there is other characet is also with 0 and 1")
        decimal_val = decimal_val *2 +int (char)
        
    return decimal_val

if __name__ == "__main__":
    try:
        binary_str = str(input("Enter a binary number: "))
        decimal_val:int = convert_binary_to_decimal(binary_str)
        print(decimal_val)
    except ValueError as e:
        print(type(e).__name__)
        print(str(e))