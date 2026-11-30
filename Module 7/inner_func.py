def order_food ():
    print ("Food ordered")
def pay_bill():
    print ("Bill paid")
def deliver_food():
    print("Food delivered")

def restaurant (task):
    print ("Restaurant started")
    task()
    print("Restaurant Finished")

restaurant (order_food)
restaurant (pay_bill)
restaurant(deliver_food)