package com.labshare.vo; public record WaitingQueueStatus(long waitingTaskId,int queuePosition,double priorityScore,long estimatedWaitingMinutes,String status) {}
