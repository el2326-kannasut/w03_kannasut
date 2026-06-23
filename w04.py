# Insert list
todo_list = []

todo_list.append("home worwk")
todo_list.append("worwkout")
todo_list.append("Gaming")

print(todo_list)

more_tasks = ["cleaning","washing"]
todo_list.extend(more_tasks)
todo_list.insert(1,"morning")
todo_list.insert(3,"sleeping")
print(todo_list)
