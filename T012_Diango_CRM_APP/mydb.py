# !/usr/bin/env python3
# _*_ coding:utf-8 _*_
"""
@File               : mydb.py
@Project            : T012_Diango_CRM_APP
@CreateTime         : 2026/12/19 17:37
@Author             : biaobro
@Software           : PyCharm
@Last Modify Time   : 2026/12/19 17:37
@Version            : 1.0
@Description        : None
"""

import mysql.connector

dataBase = mysql.connector.connect(
    host='localhost',
    user='root',
    passwd='Wazg@2020'
)

# prepare a cursor object
cursorObject = dataBase.cursor()

# create a database
cursorObject.execute("CREATE DATABASE freeCodeCamp")

print("All Done!")
