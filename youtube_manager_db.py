import sqlite3

conn=sqlite3.connect('youtube_videos.db')

cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS VIDEOS(
            id INTEGER Primary Key,
            name Text Not Null,
            time Text Not Null
    )
''')
def list_all_videos():
    cursor.execute("Select * from videos")
    for row in cursor.fetchall():
        print(row)
def add_videos(name,time):
    cursor.execute("Insert into videos (name,time) Values (?,?)",(name,time))
    conn.commit()
def update_videos(index,name1,time1):
    cursor.execute("UPDATE VIDEOS SET NAME = ?,time=? WHERE id=?",(name1,time1,index))
    conn.commit()

def delete_videos(index1):#akela hai to , lagana  zaruri hai
    cursor.execute("DELETE FROM VIDEOS WHERE ID =?",(index1,))
    conn.commit()
def main():
    while True:
        print("\n YOUTUBE MANAGER APP WITH DB")
        print("1.List all Videos")
        print("2.Add Videos")
        print("3.Update all Videos")
        print("4.Delete all videos")
        print("5.Exit the app")
        choice = input("Enter Your Choice: ")
        if choice =='1':
            list_all_videos()
        elif choice=='2':
            name=input("Enter the video name")
            time=input("Enter the video time")
            add_videos(name,time)
        elif choice=='3':
            index=int(input("ENTER YOUR CHOICE TO UPDATE"))
            name1=input("Enter the video name")
            time1=input("Enter the video time")
            update_videos(index,name1,time1)
        elif choice=='4':
            index1=int(input("ENTER YOUR CHOICE TO UPDATE"))
            delete_videos(index1)
        elif choice=='5':
            break
        else:
            print("Enter a valid integer")
    #db could'nt get corrupt
    conn.close()
if __name__ == "__main__":
    main()