


Students receive many notifications about placements, results, and events. Important notifications should be shown first.


The program fetches notifications from the given API using an access token. Then it assigns priority scores to each notification type.


- Placement = 3
- Result = 2
- Event = 1


Notifications are sorted using:
1. Notification type priority
2. Latest timestamp

This means Placement notifications come first. If two notifications have the same type, the latest one comes first.


The program displays the top 10 priority notifications.


Sorting all notifications takes O(n log n).

If notifications keep coming continuously, a heap or priority queue can be used to maintain only the top 10 efficiently.