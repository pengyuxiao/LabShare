package com.labshare.entity;

import com.baomidou.mybatisplus.annotation.*;
import lombok.*;

@Data @EqualsAndHashCode(callSuper = true) @TableName("resource")
public class Resource extends BaseEntity {
    private String resourceName; private String resourceType; private String gpuModel; private Integer gpuCount;
    private Integer gpuMemory; private Integer cpuCores; private Integer memoryGb; private Integer storageGb;
    private String cudaVersion; private String framework; private String location; private String description;
    private Integer totalCapacity; private Integer availableCapacity; private String status; private String ownerLab;
    @Version private Integer version; @TableLogic private Integer deleted;
}
