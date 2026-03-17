from datetime import datetime
from tabulate import tabulate
import random as rd
import pandas as pd
import pymysql as pc
conn = pc.connect(
  host="localhost", 
  user="root",
  password="Karan@123",
  database="mydatabase"

)
mycursor = conn.cursor()
# mycursor.execute("DROP TABLE IF EXISTS seat_book ")
# mycursor.execute("CREATE TABLE seat_book(id INT AUTO_INCREMENT PRIMARY KEY, Name VARCHAR(50), Veh_no VARCHAR(20), Travel_date DATE,Source VARCHAR(50), Destination VARCHAR(50), Seat_booked INT)")

# Main Menu--------------------------------

adm_user_name = "Admin"
adm_user_pwd = 123

def display_menu():
  print("\n--- Main Menu ---")
  print("1. Admin")
  print("2. Users")
  print("3. Exit")
  
  
def perform_option_one():
    print("Admin")

def perform_option_two():
    print("Users ")

def perform_option_three():
  print("Exit")


# Admin Section---------------------------

def display_admin_menu():
  print("\n---Admin Menu ---")
  print("1. Add Route")
  print("2. Add Vehicle")
  print("3. View Routes")
  print("4. Back to main menu")
  # print("4. Exit")

def perform_admin_option_one():
    print("Add Route")

def perform_admin_option_two():
  print("Add Vehicle")

def perform_admin_option_two():
  print("View Routes")

def perform_admin_option_four():
  print("Back to main menu")


# User Section----------------------------

def display_user_menu():
  print("\n---User Menu ---")
  print("1. Search Trip")
  print("2. Schedule Trip")
  print("3. Book Seats")
  print("4. Cancel Booking")
  print("5. View All Bookings")
  print("6. Back to main menu")
  print("7. Exit")


def perform_user_option_one():
  print("Search Trip")

def perform_user_option_two():
  print("Schedule Trip")

def perform_user_option_three():
  print("Book Seats")

def perform_user_option_four():
  print("Cancel Booking")

def perform_user_option_five():
  print("View All Bookings")

def perform_user_option_six():
  print("Back to main menu")

def perform_user_option_seven():
  print("Exit !")  

#---------------------------------------------------    ADMIN   -------------------------------------------------
# Route------------------------------------------


def Add_route():
  try:
    print("\n---Route Info Menu---\n")

    route_id = int(input("Enter Route Id = "))
    source = input("Enter Source = ")
    destination = input("Enter destination = ")
    date= input("Enter Trip Date (YYYY-MM-DD): ")

    Ins = "INSERT INTO add_route (route_id, source, destination, date) VALUES (%s, %s, %s, %s)"
    mycursor.execute(Ins, (route_id, source, destination, date))
    conn.commit()
    print(" ✔ Route added successfully!--------------------")


    print("--------- All Route Information ------------")

    mycursor.execute("SELECT * FROM mydatabase.add_route")
    myresult = mycursor.fetchall()
    for x in myresult:
      print(x)
  except Exception as e:
    print("Error adding route :", e)

# def display_route():
#   mycursor.execute("SELECT * FROM mydatabase.add_route")
#   myresult = mycursor.fetchall()
#   for x in myresult:
#     print(x)

# Vehicle----------------------------------------------

def Add_vehicle():
  try:
    print("\n---Vehicle Info Menu---\n")
    veh_mode = input("Enter vehicle Mode = ")
    veh_id = int(input("Enter vehicle Id = "))
    veh_no = input("Enter vehicle number = ")
    veh_capability = int(input("Enter Total capacity of vehicle ="))

    Ins = "INSERT INTO add_vehicle (veh_mode, veh_id, veh_no, veh_capability) VALUES (%s, %s, %s, %s)"
    mycursor.execute(Ins, (veh_mode, veh_id, veh_no, veh_capability))
    conn.commit()

    print(" ✔ Vehicle Information added Successfully!-----------")

  except Exception as e:
    print("Error adding vehicle:",e)


    # mycursor.execute("SELECT * FROM mydatabase.add_vehicle")
    # myresult = mycursor.fetchall()
    # print("-------- All Vehicle Information -------")
    # for x in myresult:
    #   print(x)

def view_routes():
  mycursor.execute("SELECT * FROM add_route")
  myresult = mycursor.fetchall()
  print("\n--- All Routes ---")
  # for x in myresult:
  #   print(x)
  if not myresult:
    print("No route found")
    return

  columns = [desc[0] for desc in mycursor.description]

  df = pd.DataFrame(myresult, columns=columns)
  print("\n------ ROUTES TABLE ------")
  print(tabulate(df, headers='keys', tablefmt='psql'))
  


#--------------------------------------------------------   USERS    -------------------------------------------------------------
# Trip ------------------------------------------------

def search_trip():
  source = input("Enter Your Starting Point = ")
  destination = input("Enter Your destination = ")

  mycursor.execute("SELECT * FROM mydatabase.add_route where source LIKE %s AND destination LIKE %s",(f"%{source}%", f"%{destination}%"))

  myresult = mycursor.fetchall()
  if myresult:
    print("\nTrip Available:")
    for x in myresult:
      print(x)
  else:
    print("No Trip found !")



def Schedule_trip():
  try:
    # trip_id = int(input("Enter Trip Id = "))
    # veh_id = int(input("Enter vehicle Id = "))
    route_id = int(input("Enter Route Id = "))
    source = input("Enter Source =")
    destination =input("Enter destination = ")
    trip_date =input("Enter Trip Date (YYYY-MM-DD): ")
    

    Ins = "INSERT INTO schedule_trip (route_id, source, destination, trip_date) VALUES (%s, %s, %s, %s)"
    mycursor.execute(Ins, (route_id, source, destination, trip_date))
    conn.commit()

    print("---------------------- ✔ Your trip is scheduled !  --------------------------------  ")
  except Exception as e:
    print("Error Scheduling Trip !")

  

# Seat Booking  -------------------------------------------------

def seat_booking():
  try:
    Name = input("Passenger Name : ")
    Veh_no = int(input("Enter Vehicle Number : "))
    Travel_date = input("Enter Travel Date (YYYY-MM-DD) : ")
    Source = input("Enter Source : ")
    Destination = input("Enter Destination :  ")
    Seats = int(input("Enter Number of Seats to Book :  "))
    

    Ins = "INSERT INTO seat_book(Name, Veh_no, Travel_date, Source, Destination, Seat_booked) VALUES ( %s, %s, %s, %s, %s, %s)"
    mycursor.execute(Ins, (Name, Veh_no, Travel_date, Source, Destination, Seats))
    conn.commit()

    print("------------Your seat is booked Successfully!-----------")

  except Exception as e:
    print("Error Booking seat:",e)

    # mycursor.execute("SELECT * FROM mydatabase.seat_book")
    # myresult = mycursor.fetchall()
    # for x in myresult:
    #   print(x)
  # print("------------Your seat is booked Successfully!-----------")


# Cancel Booking --------------------------------------------

def cancel_booking():
  Name = input("Passenger Name to Cancel = ")
  # Veh_no = int(input("Enter Vehicle Number = "))
  # Booking_date = int(input("Enter Travel Date= = "))
  # Source = input("Enter Source = ")
  # Destination = input("Enter Destination = ")
  # Seat_booked = int(input("Enter Booked Seat Number = "))
  # Status = input("Seat Confirm OR Cancel =")

  mycursor.execute("DELETE FROM seat_book WHERE Name = %s", (Name,))
  conn.commit()
  print(" ------- ✔ Booking Cancelled Successfully!-----------")

  # Ins = "INSERT INTO cancel_booking (Name, Veh_no, Booking_date, Source, Destination, Seat_booked) VALUES (%s, %s, %s, %s, %s, %s)"
  # mycursor.execute(Ins, (Name, Veh_no, Booking_date, Source, Destination, Seat_booked))
  # conn.commit()

# mycursor.execute("DELETE FROM mydatabase.seat_booking where Veh_no='Veh_no")  
# myresult = mycursor.fetchall()
# for x in myresult:
#   print(x)
# print("----------Seat Cancel Successfully!-----------")



# View All Booking ------------------------------------------

def view_all_booking():
  mycursor.execute("SELECT * FROM seat_book")
  # print("\n--- ALL BOOKINGS ---")
  # for row in mycursor.fetchall():
  #     print(row)
  myresult=mycursor.fetchall()
  if not myresult:
    print("No booking found !")
    return

  columns = [desc[0] for desc in mycursor.description]
  df = pd.DataFrame(myresult, columns=columns)

  print("\n------ ALL BOOKINGS ------")
  print(tabulate(df, headers='keys', tablefmt='psql'))


#============================================= Main =======================================

def main():
  while True:
    display_menu()
    choice = input("Enter your choice (1-3): ")

    if choice == '1':
      perform_option_one()
      adm_user  = input("Enter Admin UserName =")
      adm_pwd = int(input("Enter Admin Password = "))
      if(adm_user == adm_user_name and adm_pwd == adm_user_pwd):
        while True:
          # print("Welcome !")
          display_admin_menu()

          admin_choice = input("Enter Choice (1-3):") 
          if admin_choice == '1':
            Add_route()
            
          elif admin_choice == '2':
            Add_vehicle()
          
          elif admin_choice == '3':
            view_routes()
          
          elif admin_choice == '4':
            break

          else:
            print("Invalid Choice !")
      
      else:
        print("Wrong Username OR Password !")
      

    elif choice == '2':
      perform_option_two()
      display_user_menu()
      user_choice = input("Enter User Choice :")
      if user_choice == '1':
        print("\nSearch Trip :")
        
        search_trip()
    

      elif user_choice == '2':
        perform_user_option_two()
        print("\nSchedule Trip  :")
        Schedule_trip()
       
      
      elif user_choice == '3':
        print("\nBook Seats :")
        view_routes()
        seat_booking()

      elif user_choice == '4':
        print("\n Cancel Booking : :")
        
        cancel_booking()

      elif user_choice == '5':
      
        view_all_booking()

      
      elif user_choice == '6':
        display_menu()

      else:
        exit()


    elif choice == '3':
      print("Exit !")

      break
    else:
      print("Invalid choice. Please enter a number between 1 and 4.")

  
if __name__ == "__main__":
    main()