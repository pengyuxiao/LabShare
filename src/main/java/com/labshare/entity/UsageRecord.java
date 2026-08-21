package com.labshare.entity;
import com.baomidou.mybatisplus.annotation.TableName; import lombok.*; import java.time.LocalDateTime; import java.math.BigDecimal;
@Data @EqualsAndHashCode(callSuper=true) @TableName("usage_record") public class UsageRecord extends BaseEntity { private Long reservationId; private Long userId; private Long resourceId; private LocalDateTime actualStartTime; private LocalDateTime actualEndTime; private BigDecimal actualHours; private String usageStatus; }
