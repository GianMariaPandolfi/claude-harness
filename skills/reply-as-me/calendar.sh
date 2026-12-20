#!/bin/zsh
# Apple Calendar events for today + N days (default 7). Read only.
# For work events it prints only date and time: the assistant is personal.
DAYS=${1:-7}
# WORK is the name of the work calendar.
WORK="Calendario"
echo "## Personal"
icalBuddy -ec "$WORK" -nrd -df "%a %d/%m" -tf "%H:%M" -iep "title,datetime" -po "datetime,title" eventsToday+$DAYS
echo "## Busy (work)"
icalBuddy -ic "$WORK" -nrd -df "%a %d/%m" -tf "%H:%M" -iep "datetime" eventsToday+$DAYS
