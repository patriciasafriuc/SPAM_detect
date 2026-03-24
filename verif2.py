

def spam(item):
    with open(item, 'r') as file:
        content = file.read()
        lines = content.splitlines()

    # inf = content.count('inf')
    # cln = content.count('cln')

    # total = inf + cln

    # inf_percent = float((inf * 100) / total)
    # cln_percent = float((cln * 100) / total)

    # print('Infected percent = ' + str(inf) + '/' + str(total) + ' = ' + str(inf_percent) + '\n')
    # print('Clean percent = ' + str(cln) + '/' + str(total) + ' = ' + str(cln_percent))


    inf_right = 0
    cln_right = 0
    cln = 0
    inf = 0

    for line in lines:
        if 'Clean'in line:
            cln += 1
            if 'cln' in line:
                cln_right += 1

        if 'Spam' in line:
            inf += 1
            if 'inf' in line:
                inf_right += 1

    inf_percent = float((inf_right * 100) / inf)
    #cln_percent = float((cln_right * 100) / cln)


    print('Infected percent = ' + str(inf_right) + '/' + str(inf) + ' = ' + str(inf_percent) + '\n')
    #print('Clean percent = ' + str(cln_right) + '/' + str(cln) + ' = ' + str(cln_percent))




spam('huh.txt')
