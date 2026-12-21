file=open('demo.txt','w')
file.write('hi, rajkumar \n')

file.writelines([
    'first_line \n',
    'second_line \n',
    'third_line \n'
])

file.close()