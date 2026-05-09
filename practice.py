import datetime
import functions
# Using datetime module 
now = datetime.datetime.now() 
print(now)                          # Current date and time 
print(now.strftime("%Y-%m-%d"))     # Current date in YYYY-MM-DD format

    
payment= functions.calculate_simple_interest(20000)    # Original value  
print(payment)                      # Payment amount