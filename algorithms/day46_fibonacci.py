fibonachi =[0,1]
while True:
    try:
        adad = int(input("adad vared konid"))
        break
    except ValueError:
        print("horof vared nakonid")
while True:
  try:
    if adad <= 0:
         adad = int(input(" adad eshtebah ast adad vared konid"))
    elif adad >= 1 :
        print("adad save shod")
        break
  except ValueError:
      print("adad faghat vared konid:")
while True:
    newadad = fibonachi[-1]+fibonachi[-2]
    if newadad <= adad:
        fibonachi.append(newadad)
    else:
        print(f"fibonachi be adad resid {adad} akharin adad ghabl ezefe shodan {newadad}")
        break
print(fibonachi)
