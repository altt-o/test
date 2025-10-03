file=open('grades.txt','r',encoding='utf-8')
text=file.readlines()
file.close()

students = list(map(
    lambda line: (
        line.split(":")[0].strip(),
        list(map(int, line.split(":")[1].split(",")))
    ),
    text
))
print(students)

avg=None
avg_list=[]

for i in students:
    for j in i:
        if type(j)==list:
            if len(j)==0:
                avg=0
            else:
                avg=sum(j)/len(j)
                avg_list.append(avg)
    print(f'{i[0]} - {avg}')


new_students=sorted(students,key=lambda x: x[1],reverse=True)
print(new_students)

new_students=list(filter(lambda x:(sum(x[1])/len(x[1]))>85, new_students))
print(new_students)

file=open('top_students', 'w',encoding='utf-8')
for i in new_students:
    name=i[0]
    avg=sum(i[1])/len(i[1])
    file.write(f'{name} - {str(avg)}\n')
