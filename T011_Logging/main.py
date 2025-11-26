# !/usr/bin/env python3
# _*_ coding:utf-8 _*_
"""
@File               : main.py
@Project            : T011_Logging
@CreateTime         : 2025/11/26 22:14
@Author             : biaobro
@Software           : PyCharm
@Last Modify Time   : 2025/11/26 22:14 
@Version            : 1.0
@Description        : None
"""
import logging
import time
import random

# step 1: setup logging
# DEBUG,INFO,WARNING,ERROR,CRITICAL
logging.basicConfig(
    filename='payments.log',
    filemode='w',
    level=logging.DEBUG,
    format='%(asctime)s | %(levelname)s | %(message)s'
)


def check_inventory(item_id):
    logging.debug(f'Inventory check started for item: {item_id}')
    time.sleep(0.5)
    if random.choice([True, False]):
        raise Exception('Inventory service down')
    logging.info(f'Inventory available for item: {item_id}')


def process_payment(user_id, amount):
    logging.debug(f"Payment started for user: {user_id} | Amount: {amount}")
    time.sleep(0.5)
    if random.choice([True, False]):
        raise Exception(f'Payment gateway is slow for user: {user_id}')
    logging.info(f'Payment successful for user: {user_id}')


def confirm_order(order_id):
    logging.info(f"Order confirmed | Order ID: {order_id}")


def handle_order(order_id, user_id, item_id, amount):
    logging.info(f"New order received | Order ID: {order_id}")
    try:
        check_inventory(item_id)
        process_payment(user_id, amount)
        confirm_order(order_id)
        logging.info(f"Order completed | Order ID: {order_id}")
    except Exception as e:
        logging.error(f"Order failed | Order ID: {order_id} | Reason: {str(e)}")


# Simulate 3 orders
if __name__ == '__main__':
    for i in range(3):
        handle_order(
            order_id=f"ORD{i+100}",
            user_id=f"USR{i+1}",
            item_id=f"IYM{i+1}",
            amount=500 + i*100
        )
