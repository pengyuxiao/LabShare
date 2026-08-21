package com.labshare.entity;
import com.baomidou.mybatisplus.annotation.TableName; import lombok.*;
@Data @EqualsAndHashCode(callSuper=true) @TableName("ai_task") public class AiTask extends BaseEntity { private Long userId; private String taskType; private Long referenceId; private String status; private Integer retryCount; private String errorMessage; }
