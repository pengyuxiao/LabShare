package com.labshare.evaluation.mq;
public record EvalMessage(String eventId,String type,String payload,int failTimes,boolean alwaysFail) {}
