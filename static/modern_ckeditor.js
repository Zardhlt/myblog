// 简化版CKEditor配置 - 适用于博客网站
CKEDITOR.editorConfig = function(config) {
    // 使用博客友好的工具栏配置
    config.toolbar = [
        { name: 'basicstyles', items: ['Bold', 'Italic', 'Underline'] },
        { name: 'paragraph', items: ['NumberedList', 'BulletedList', '-', 'Blockquote'] },
        { name: 'links', items: ['Link', 'Unlink'] },
        { name: 'insert', items: ['Image', 'Table'] },
        { name: 'document', items: ['Source'] },
        { name: 'tools', items: ['Maximize'] }
    ];
    
    // 编辑器高度和宽度
    config.height = 350;
    config.width = '100%';
    
    // 禁用调整大小
    config.resize_enabled = false;
    
    // 移除不必要的插件
    config.removePlugins = 'elementspath';
    
    // 简化对话框窗口
    config.removeDialogTabs = 'image:advanced;link:advanced';
    
    // 设置默认字体大小
    config.fontSize_defaultLabel = '16px';
    
    // 启用自动增长
    config.autoGrow_onStartup = true;
    config.autoGrow_minHeight = 300;
    config.autoGrow_maxHeight = 600;
    
    // 图像上传配置
    config.image_prefillDimensions = false;
    
    // 配置图像对话框默认显示上传标签
    config.on = {
        dialogDefinition: function(ev) {
            var dialogName = ev.data.name;
            var dialogDefinition = ev.data.definition;
            
            // 修改图像对话框
            if (dialogName == 'image') {
                // 获取上传标签页
                var uploadTab = dialogDefinition.getContents('Upload');
                
                // 如果存在上传标签页，则默认选中
                if (uploadTab) {
                    dialogDefinition.onShow = function() {
                        this.selectPage('Upload');
                    };
                }
            }
        }
    };
};