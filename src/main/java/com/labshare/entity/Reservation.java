package com.labshare.entity;

import com.baomidou.mybatisplus.annotation.TableName;
import lombok.*;
import java.time.LocalDateTime;

@Data @EqualsAndHashCode(callSuper = true) @TableName("reservation")
public class Reservation extends BaseEntity {
    private Long userId; private Long resourceId; private LocalDateTime startTime; private LocalDateTime endTime;
    private Integer estimatedHours; private String status; private String taskType; private String taskDescription;
    private Integer requiredGpuMemory; private Integer requiredGpuCount; private Integer requiredCpuCores; private Integer requiredMemoryGb;
    private Integer capacity; private Integer version;
}
