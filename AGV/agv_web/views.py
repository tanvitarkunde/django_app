from django.shortcuts import render
from django.http import HttpResponse

#global data
from math import inf

mat= [[0,3,0,0,0,0,0,0,0,0,0,0,0,0,0,15,0,0,0,0],
[3,0,2,5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
[0,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
[0,5,0,0,2,0,0,0,0,0,0,0,0,0,0,0,6,0,0,0],
[0,0,0,2,0,2,0,2,0,0,0,0,0,0,0,0,0,0,0,0],
[0,0,0,0,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
[0,0,0,0,0,0,0,2,0,0,0,0,0,0,0,0,0,0,0,0],
[0,0,0,0,2,0,2,0,2,0,2,0,0,0,0,0,0,0,0,0],
[0,0,0,0,0,0,0,2,0,0,0,0,0,0,0,0,0,0,0,0],
[0,0,0,0,0,0,0,0,0,0,2,0,0,0,0,0,0,0,0,0],
[0,0,0,0,0,0,0,2,0,2,0,2,0,2,0,0,0,0,0,0],
[0,0,0,0,0,0,0,0,0,0,2,0,0,0,0,0,0,0,0,0],
[0,0,0,0,0,0,0,0,0,0,0,0,0,2,0,0,0,0,0,0],
[0,0,0,0,0,0,0,0,0,0,2,0,2,0,2,2,0,0,0,0],
[0,0,0,0,0,0,0,0,0,0,0,0,0,2,0,0,0,0,0,0],
[15,0,0,0,0,0,0,0,0,0,0,0,0,2,0,0,0,0,0,8],
[0,0,0,6,0,0,0,0,0,0,0,0,0,0,0,0,0,5,0,0],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,5,0,2,9],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2,0,0],
[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,8,0,9,0,0]]

inf = float('inf')
direction = [[inf,15,1,inf],
[0,2,3,inf],
[inf,inf,inf,1],
[1,4,16,inf],
[inf,7,5,3],
[4,inf,inf,inf],
[inf,inf,7,inf],
[6,10,8,4],
[7,inf,inf,inf],
[inf,inf,10,inf],
[9,13,11,7],
[10,inf,inf,inf],
[inf,inf,13,inf],
[12,15,14,10],
[13,inf,inf,inf],
[0,inf,19,13],
[3,17,inf,inf],
[inf,19,18,16],
[17,inf,inf,inf],
[15,inf,inf,17]]


# Create your views here.
def home(request):
    start=request.POST.get('robotA_start')
    curr_direct = request.POST.get('robotA_dir')
    goal=request.POST.get('robotA_end')
    print(start,curr_direct,goal)

    flag=0
    path = find_shortest_path(mat,int(start),int(goal))
    while(flag==0):
        dir_arr = find_direction(path,curr_direct,direction)
        print(path,"\n",dir_arr)
        cnt=0
        [val,count] = actions(dir_arr,cnt)
        print(count,"count")
        if(val==1):
            new_mat = mat
            a=path[count+1]
            b=path[count]

            new_mat[a][b] =  new_mat[b][a]=0
            path = find_shortest_path(new_mat,path[count-1],int(goal))
            print(path)
            flag=0
        else:
            flag=1

    return render(request, 'agv_web/index.html')

def about(request):
    return render(request, 'agv_web/about.html')

def find_all(mat, start, end=-1):
    n = len(mat)

    dist = [inf]*n
    dist[start] = mat[start][start]  # 0

    spVertex = [False]*n
    parent = [-1]*n

    path = [{}]*n

    for count in range(n-1):
        minix = inf
        u = 0

        for v in range(len(spVertex)):
            if spVertex[v] == False and dist[v] <= minix:
                minix = dist[v]
                u = v

        spVertex[u] = True
        for v in range(n):
            if not(spVertex[v]) and mat[u][v] != 0 and dist[u] + mat[u][v] < dist[v]:
                parent[v] = u
                dist[v] = dist[u] + mat[u][v]

    for i in range(n):
        j = i
        s = []
        while parent[j] != -1:
            s.append(j)
            j = parent[j]
        s.append(start)
        path[i] = s[::-1]

    return (dist[end], path[end]) if end >= 0 else (dist, path)


def find_shortest_path(mat, start, end=-1):
    return find_all(mat, start, end)[1]


def find_shortest_distance(mat, start, end=-1):
    return find_all(mat, start, end)[0]

def find_direction(path,curr_direct,direction):
    res=[]
    d = {'north':1,'east':2,'south':3,'west':4}
    curr = d[curr_direct]
    for i in range(len(path)-1):
        x = direction[path[i]]
        for j in range(len(x)):
            if(path[i+1]==x[j]):
                while(curr!=j+1):
                    if(curr<j+1 and (j+1)-curr <=2):
                        res.append('right')
                        curr+=1
                    else:
                        res.append('left')
                        if(curr==1):
                            curr=4
                        else:
                            curr-=1
                res.append('forward')
    return res

def check_for_obstacle(cnt):
    print(cnt,"cnt")
    if(cnt==3):
        return 1
    else:
        return 0

def actions(dir_arr,cnt):
    i=0
    forward_cnt=0
    
    while(i<len(dir_arr)):
        
        if(dir_arr[i]=='forward'):
            #check for obstacle function (0=no obstacle, 1=obstacle)
            res = check_for_obstacle(cnt)
            if(res==1):
                print("obstacle")
                return [1,forward_cnt]
            cnt+=1
            forward_cnt+=1

            print("forward")
        elif(dir_arr[i]=='left'):
            print("left")
        else:
            print("right")
        i+=1
    return [0,forward_cnt]
