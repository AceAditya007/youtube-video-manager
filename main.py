import json

def load_data():
    try:
        with open('youtube.txt','r')as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_data_helper(videos):
    with open('youtube.txt','w+') as o:
        #kisse likhna hai (videos ko) kaha file as o me
        json.dump(videos,o)

def list_all_vids(videos):
    print("\n")
    print("*"*43)
    for index,video in enumerate(videos,start=1):
        print(f"{index}.{video['name']} :  {video['time']}")
    print("\n")
    print("*"*43)
    save_data_helper(videos)
def create_vids(videos):
    name=input("enter video name:")
    time=input("enter video time")
    videos.append({'name':name,'time':time})
    save_data_helper(videos)
def update_vids(videos):
    list_all_vids(videos)
    index=int(input("enter the list number to update"))
    1<=index<=len(videos)
    name=input("Enter the name to update")
    time=input("Enter the time to update")
    videos[index-1]={'name':name,'time':time}
    save_data_helper(videos)
def delete_vids(videos):
    list_all_vids(videos)
    index=int(input("enter the list number to update"))
    1>=index>=len(videos)
    del videos[index-1]
    save_data_helper(videos)

def main():
    videos=load_data()
    while(True):
        print("\n Welcome to Youtube Manager App\n")
        print("1.List all Videos")
        print("2.Add Videos")
        print("3.Update all Videos")
        print("4.Delete all videos")
        print("5.Exit the app")
        print(" ")

        choice = input("Enter your Choice")
        #print(videos)
        match choice:
            case '1':
                list_all_vids(videos)
            case '2':
                create_vids(videos)
            case '3':
                update_vids(videos)
            case '4':
                delete_vids(videos)
            case '5':
                break
            #if number other than 1-5
            case _:
                print("Invalid number")

if __name__ ==  "__main__":
    main()