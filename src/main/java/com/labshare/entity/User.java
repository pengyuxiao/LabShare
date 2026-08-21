package com.labshare.entity;

import com.baomidou.mybatisplus.annotation.*;
import lombok.*;

@Data @EqualsAndHashCode(callSuper = true) @TableName("lab_user")
public class User extends BaseEntity {
    private String username; private String password; private String name; private String role; private String grade;
    private String researchDirection; private String email; private String status; private Integer profileVersion;
    @Version private Integer version;
    @TableLogic private Integer deleted;
}
