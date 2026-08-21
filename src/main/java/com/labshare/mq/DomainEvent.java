package com.labshare.mq; import java.time.Instant;
public record DomainEvent(String eventId,String eventType,Long aggregateId,Instant occurredAt,String payload) {}
