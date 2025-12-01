# # def filter_sales_above_threshold(sales: list, threshold: int):
# #     """
# #     QUESTION 1
# #     ----------------------------------------
# #     Given a list of sales amounts (integers), return a NEW list containing 
# #     only values above the threshold.
    
# #     Example: filter_sales_above_threshold([100, 250, 75, 300], 150) → [250, 300]
    
# #     Logic:
# #     - Do NOT modify the original list
# #     - Return empty list if no values qualify
# #     - Use a loop or list comprehension
# #     """
# #     # TODO: Write your code here
# #     pass
    
# #     list=[]
# #     for i in list:
# #        if i>threshold:
# #           return i
# #        else:
# #           return list
# # print(filter_sales_above_threshold([100, 250, 75, 300], 150))


# # def count_product_codes(codes: list, prefix: str):
# #     """
# #     QUESTION 2
# #     ----------------------------------------
# #     Given a list of product codes (strings) and a prefix (string),
# #     count how many codes START with the given prefix (case-sensitive).
    
# #     Example: count_product_codes(["PROD-001", "PROD-002", "SERV-001"], "PROD") → 2
    
# #     Logic:
# #     - Return 0 if no matches found
# #     """
# #    #  # TODO: Write your code here
# #    #  pass
   
  
# # prefix=0  
# # count=(["PROD-001", "PROD-002", "SERV-001"], "PROD")
# # count_prefix=count[1] 
# # for i in count:
# #    prefix=prefix+1
# # print(prefix)

#     count = 0
#     for code in codes:
#         if code.startswith(prefix):
#             count += 1
#     return count



def calculate_moving_average(numbers: list, window_size: int):
    """
    QUESTION 3
    ----------------------------------------
    Calculate the average of the LAST window_size elements in the list.
    
    Example: calculate_moving_average([10, 20, 30, 40, 50], 3) → 40.0
    (average of last 3: 30, 40, 50)
    
    Logic:
    - If the list has fewer elements than window_size, use all available elements
    - Return the average as a float rounded to 2 decimal places
    - Return 0.0 for empty list
    """
   #  # TODO: Write your code here
   #  pass
    total=sum(numbers)
    result=total/window_size
    return result
print(calculate_moving_average([10, 20, 30, 40, 50], 3))