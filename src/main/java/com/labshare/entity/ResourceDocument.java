package com.labshare.entity;
import com.baomidou.mybatisplus.annotation.TableName; import lombok.*;
@Data @EqualsAndHashCode(callSuper=true) @TableName("resource_document") public class ResourceDocument extends BaseEntity { private Long resourceId; private String fileName; private String fileType; private String storagePath; private String status; private Integer chunkCount; }
