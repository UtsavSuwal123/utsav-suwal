#Set Operations
''' Ask user for movies released in year 2025 and store as set. Ask user again for movies watched (any year)
and perform following

    Find movies released in 2025 that user has watched
    Find movies released in 2025 that user has not watched
    Find movies watched by user that were not released in 2025 '''
'''
movies_relesed=set(input(" Enter movies released in year 2025").split(','))
movies_watched=set(input(" Enter movies watched in any year").split(','))
movies_intersection=movies_relesed.intersection(movies_watched)
print(f'movies released in 2025 that user has watched is {movies_intersection}')
'''

''' 
movies_released=set(input('Enter movies released in 2025').split(','))
movies_watched=set(input('Enter movies watched for any year').split(','))
not_watched_movie=movies_released.difference(movies_watched)
print(f' movies released in 2025 that user has not watched is {not_watched_movie}')
'''
'''
movies_released=set(input('Enter movies released in 2025').split(','))
movies_watched=set(input('Enter movies watched for any year').split(','))
not_watched_movie=movies_watched.difference(movies_released)
print(f'movies watched by user that were not released in 2025 is {not_watched_movie}')
'''




''' 
Daaraz found that their top electronic gadget buyer's are ram, shyam, sita, hari. 
Cosmetic buyers are hari, sita, gita, rita. 
Top grocery buyer's are ram, hari, gita and rabi. Find:

    Customers are top buyers of all electronics, cosmetics and groceries
    Customers who are top buyer of single category only
    Customers who are top buyers of exactly two categories
    All unique customers who are top buyers of at least one category
    Customers who are top buyers of electronics but not cosmetics
'''
'''
electronic_gadget_buyer={"ram",'shyam','sita','hari'} 
Cosmetic_buyers={'hari','sita','gita','rita'}
Top_grocery_buyer={'ram','hari','gita','rabi'}
'''
'''
top_buyers_of_all=electronic_gadget_buyer.union(Cosmetic_buyers).union(Top_grocery_buyer)
print(f'Customers are top buyers of all electronics, cosmetics and groceries are {top_buyers_of_all}')
'''  

''' 
top_buyer_of_single_category_only=(electronic_gadget_buyer | Cosmetic_buyers | Top_grocery_buyer)-((electronic_gadget_buyer &  Cosmetic_buyers)|( Cosmetic_buyers & Top_grocery_buyer)|(Top_grocery_buyer & electronic_gadget_buyer))
print(f'Customers who are top buyer of single category only are {top_buyer_of_single_category_only}')
'''

''' 
Customers_who_are_top_buyers_of_exactly_two_categories=((electronic_gadget_buyer & Cosmetic_buyers) | (Top_grocery_buyer & Cosmetic_buyers) |(Top_grocery_buyer & electronic_gadget_buyer)).difference(electronic_gadget_buyer & Top_grocery_buyer &  Cosmetic_buyers)
print(f'Customers_who_are_top_buyers_of_exactly_two_categories is {Customers_who_are_top_buyers_of_exactly_two_categories}')
'''
''' 
All_unique_customers_who_are_top_buyers_of_at_least_one_category=(electronic_gadget_buyer | Cosmetic_buyers | Top_grocery_buyer)
print(f'All_unique_customers_who_are_top_buyers_of_at_least_one_category is {All_unique_customers_who_are_top_buyers_of_at_least_one_category}') 
'''
'''
electronics_but_not_cosmetics=electronic_gadget_buyer.difference(Cosmetic_buyers)
print(f'electronics_but_not_cosmetics is {electronics_but_not_cosmetics}') 
'''
#Data related Operations
''' 
Store list as ["book", "book", "pen", "pen", "pen", "pencil", "marker", "notebook"]

    Save unique items sold in stationary shop in a set as unq_items_set and display the result
    Find and display total number of unique items sold in stationary shop
    Add sticky_notes to unq_items_set set and display updated set
    Remove pen from unq_items_set set and display updated set
    Check if stapler is present in unq_items_set set and display result
    Remove eraser from unq_items_set and display result. Shouldn't give error if not present
    Assign new_items as ["highlighter", "chart_paper"]. Add all items from new_items to unq_items_set and display updated set
'''
''' 
stationary_shop=["book", "book", "pen", "pen", "pen", "pencil", "marker", "notebook"]
unq_items_set=set(stationary_shop)
print(f'unique items sold in stationary shop is {unq_items_set}')

unique_items_sold_in_stationary_shop=len(unq_items_set)
print(unique_items_sold_in_stationary_shop)

unq_items_set.add('sticky_notes')
print(unq_items_set)

unq_items_set.remove('pen')
print(unq_items_set)

check='stapler' in unq_items_set
print(check)

unq_items_set.discard('eraser')
print(unq_items_set)

new_items=["highlighter", "chart_paper"]
#set(new_items)
unq_items_set.update(new_items)
print(unq_items_set) 
'''