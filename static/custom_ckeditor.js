// 自定义CKEditor配置
CKEDITOR.editorConfig = function(config) {
    // 简化工具栏
    config.toolbar = [
        { name: 'basicstyles', items: ['Bold', 'Italic', 'Underline', 'Strike', '-', 'RemoveFormat'] },
        { name: 'paragraph', items: ['NumberedList', 'BulletedList', '-', 'Outdent', 'Indent', '-', 'Blockquote'] },
        { name: 'links', items: ['Link', 'Unlink'] },
        { name: 'insert', items: ['Image', 'Table'] },
        { name: 'clipboard', items: ['Undo', 'Redo'] },
        { name: 'document', items: ['Source'] }
    ];
    
    // 限制编辑器高度
    config.height = 300;
    
    // 移除不必要的插件
    config.removePlugins = 'elementspath';
    
    // 简化对话框窗口
    config.removeDialogTabs = 'image:advanced;link:advanced';
    
    // 设置默认字体大小
    config.fontSize_defaultLabel = '14px';
    
    // 禁用自动增长
    config.autoGrow_onStartup = false;
    
    // 简化颜色选择器
    config.colorButton_colors = '000000,FFFFFF,FF0000,00FF00,0000FF';
    
    // 图像上传配置：移除图像预览和大部分图像属性选项
    config.image_prefillDimensions = false;
    config.image_previewText = ' ';
    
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
                
                // 移除图像信息标签页中的部分元素以简化界面
                var infoTab = dialogDefinition.getContents('info');
                if (infoTab) {
                    // 移除预览区域
                    var preview = infoTab.get('preview');
                    if (preview) {
                        preview.hidden = true;
                    }
                    
                    // 移除尺寸输入框
                    var width = infoTab.get('width');
                    if (width) {
                        width.hidden = true;
                    }
                    
                    var height = infoTab.get('height');
                    if (height) {
                        height.hidden = true;
                    }
                }
            }
        }
    };
};