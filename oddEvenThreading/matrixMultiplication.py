import threading

def matrixMul():
    x = [[12, 7, 3],
         [4, 5, 6],
         [7, 8, 9]]
    # 3x4 matrix
    y = [[5, 8, 1],
         [6, 7, 0],
         [4, 9, 1]]
    result = [[0,0,0],[0,0,0],[0,0,0]]
    #multiply the matrix
    for i in range(len(x)): #rows
        for j in range(len(y[0])): #columns
            for k in range(len(y)):
                result[i][j] += x[i][k]*y[k][j]

    #display
    for r in result:
        print(r)


#main function
if __name__ == "__main__":
    t1 = threading.Thread( target = matrixMul )
    t1.start()
    t1.join()
