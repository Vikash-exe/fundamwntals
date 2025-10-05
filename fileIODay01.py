# from docx import Document
# file = Document(r"C:\Users\VIKASH KUMAR\Downloads\Final_Report00111[1].docx")
# for para in file.paragraphs:
#     print(para.text)
#######################################################################

# file = open("sample.txt","r")
# line1 = file.readline()
# print(line1)
# line2 = file.readline()
# print(line2)
# file.close()
#########################################################################
# with open ("demo.txt","w+") as f:
#     f.write("HI everyone\n")
#     f.write("I am learning python and java\n")
#     f.write("I am learning file io using python\n")
#     f.readlines()
#     f.close()
###########################################################################
# with open ("demo.txt","r") as f:
#     content = f.read()
#     new_content = content.replace("python","javascript")
#     print(new_content)
# with open ("demo.txt","w") as f:
#     f.write(new_content)
#     f.close()
###########################################################################
# with open ("demo.txt","r") as f:
#     content = f.read()
#     word = "learning"
#     if (content.find(word)) != -1:  
#         print(f"{word} is present in the file")
##########################################################################
with open ("demo.txt","r") as f:
    content = f.read()
    word = "learning"
def line_count(word):
    with open ("demo.txt","r") as f:
        count = 0
        for line in f:
            if word in line:
                count += 1
        return count
print(f"{word} is present in line number: {line_count(word)}")