package com.labshare.entity;
import com.baomidou.mybatisplus.annotation.TableName; import lombok.*;
@Data @EqualsAndHashCode(callSuper=true) @TableName("user_profile") public class UserProfile extends BaseEntity { private Long userId; private String researchDirection; private String preferredGpu; private Integer averageGpuMemory; private Double averageDuration; private String taskTags; private Integer profileVersion; }
