import numpy as np
import forward_prop

class Node:
    def __init__(self,value,remark): 
        self.data = value
        self.next = None
        self.remark = remark

class LinkedList:
    def __init__(self):
        self.head = None
        self.n = 0

    def __len__(self):
        return self.n
        
    def insert_head(self,value,remark):
        new_node = Node(value,remark)
        new_node.next = self.head
        self.head = new_node
        self.n += 1

    def __str__(self):
        if self.head == None:
            return "No info to display"
        result = ""
        counter = 1
        curr = self.head
        while curr!= None:
            result = result + f"patient: [{counter}], Value: {str(curr.data)}, " + "Remark: [" + str(curr.remark)+ "]" + "\n"
            curr = curr.next
            counter+=1
        return result

    def append(self,value,remark):
        new_node  = Node(value,remark)
        if self.head == None:
            self.head = new_node
        else:
            curr = self.head
            while curr.next!= None:
                curr = curr.next
            curr.next = new_node
        self.n += 1   

    def clear(self):
        self.head = None
        self.n = 0

    def delete_head(self):
        if self.head == None:
            return "Empty LinkedList"
        self.head = self.head.next
        self.n  -= 1

    def pop(self):
        if self.head == None:
            return "Empty LinkedList"
        if self.head.next== None:
            return self.clear()

        curr = self.head
        while curr.next.next!= None:
            curr = curr.next
        curr.next = None
        self.n -= 1

    def __getitem__(self,index):
        curr = self.head
        pos = 1  
        while curr!= None:
            if pos == index:
                details = f"Patient[{curr.data}] Remark[{curr.remark}]"
                print(details)
                return
            curr = curr.next
            pos += 1 
        return "Index out of range"

    def __delitem__(self,index):
        if self.head == None:
            return "Empty LinkedList"
        if index == 1:  
            return self.delete_head()
        if self.n == index:  
            return self.pop()
        curr = self.head
        pos = 1  
        while(curr.next!= None):
            if pos == index-1:  
                curr.next = curr.next.next
                self.n -= 1 
                return "Item deleted successfully"
            curr = curr.next
            pos += 1
        return "Item not found" 

def main():
    print("===========================================================================================")
    print("Enter \n \"1\"-Add patient info, \"2\"-Delete pateint info")
    print("\n \"3\"-View specific patient info, \"4\"-Delete specific patient info")
    print("\n \"5\"-View all patient info, \"6\"-Delete all patient info")
    print("\n \"7\"-View Number of patient, \"8\"-Exit")
    X = int(input())

    match X:
        case 1:
            print("Press: 1 for direct entry or Press: 2 for model entry")
            num = int(input())
            match num:
                case 1:
                    try:
                        value = int(input("Enter the value: "))
                    except ValueError:
                        print("The input value must be an integter")
                        main()
                    remark = input("Enter the remark: ")
                    l.append(value,remark)
                    print("New patient has been added")
                    main()
                case 2:
                    in_vector = []
                    print("Enter the values one by one")
                    features = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 
                      'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']
                    for feature in features:
                        try:
                            x = int(input(f"{feature}:"))
                        except ValueError:
                            print("The input value must be an integter")
                            main()
                        in_vector.append(x)
                    feature_vector = np.array(in_vector)
                    print(feature_vector)
                    feature_vector = feature_vector.reshape(1,13)
                    value = forward_prop.predict(feature_vector)
                    print(f"the prediction is {value}")
                    remark = input("Enter the remark: ")
                    l.append(value,remark)
                    print("New patient has been added")
                    main()

                    


        case 2:
            l.pop()
            print("Patient info deleted")
            main()
        case 3:
            number = int(input("Enter the patients number: "))
            if number > len(l):
                print("Out of range")
            else:    
                print(l[number])
                main()
        case 4:
            number = int(input("Enter the patients number"))
            del l[number]
            print("Data deleted sucessfully")
            main()
        case 5:
            print(l)
            main()
        case 6:
            l.clear()
            print("All Pateints data deleted")
            main()
        case 7:
            print(f"Total number of patients are {len(l)}")
            main()
        case 8:
            print("Thanks for using our program!!")

if __name__ == "__main__":
    print("~~~~~~~~~~~~")
    print("~~~~~~~~~~~~")
    print("Welcome Doc")
    print("~~~~~~~~~~~~")
    print("~~~~~~~~~~~~")
    l = LinkedList()
    main()