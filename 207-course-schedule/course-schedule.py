class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        adjList = {i : [] for i in range(numCourses)}
        inDegree = {i : 0 for i in range(numCourses)}

        for course, prereq in prerequisites:
            adjList[prereq].append(course)
            inDegree[course] += 1

        doneCourses = []
        q = deque()

        for i in range(numCourses):
            if inDegree[i] == 0:
                q.append(i)

        while q:
            course = q.popleft()
            doneCourses.append(course)

            for nextCourse in adjList[course]:
                inDegree[nextCourse] -= 1

                if inDegree[nextCourse] == 0:
                    q.append(nextCourse)

        if len(doneCourses) == numCourses:
            return True
        else:
            return False

        
        