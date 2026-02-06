def get_final_price(price,discount):
	final_price=price-discount
	return final_price
shirt_price=1000
dis_price=200
pay=get_final_price(shirt_price,dis_price)
print (f"shirt price is: {shirt_price}taka")
print (f"discount price is: {dis_price}taka")
print ("--------------------")
print (f"you have pay for buy : {pay}taka")
