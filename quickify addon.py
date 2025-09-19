import bpy

# Custom operator to apply all modifiers
class OBJECT_OT_apply_all_modifiers(bpy.types.Operator):
    bl_idname = "object.apply_all_modifiers"
    bl_label = "Apply All Modifiers"

    @classmethod
    def poll(cls, context):
        return context.object and context.object.modifiers

    def execute(self, context):
        obj = context.object
        for mod in obj.modifiers[:]:  # copy list because we’re modifying
            bpy.ops.object.modifier_apply(modifier=mod.name)
        self.report({'INFO'}, "All modifiers applied")
        return {'FINISHED'}

class Panel(bpy.types.Panel):
    bl_label = "Object"
    bl_idname = "PT_Panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Quickify'
    
    def draw(self, context):
        layout = self.layout
        # Add Plane
        row = layout.row()
        row.label(text="Add Plane", icon='MESH_PLANE')
        row = layout.row()
        row.operator("mesh.primitive_plane_add")
        # Add Cube
        row = layout.row()
        row.label(text="Add Cube", icon='CUBE')
        row = layout.row()
        row.operator("mesh.primitive_cube_add")
        # Add UV Sphere
        row = layout.row()
        row.label(text="Add UV Sphere", icon='MESH_UVSPHERE')
        row = layout.row()
        row.operator("mesh.primitive_uv_sphere_add")
        # Add Cylinder
        row = layout.row()
        row.label(text="Add Cylinder", icon='MESH_CYLINDER')
        row = layout.row()
        row.operator("mesh.primitive_cylinder_add")
        # Add Monkey
        row = layout.row()
        row.label(text="Add Monkey", icon='MONKEY')
        row = layout.row()
        row.operator("mesh.primitive_monkey_add")
        # Add Camera
        row = layout.row()
        row.label(text="Add Camera", icon='VIEW_CAMERA')
        row = layout.row()
        row.operator("object.camera_add")

class Panel2(bpy.types.Panel):
    bl_label = "Transform"
    bl_idname = "PT_Panel2"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Quickify'
    
    def draw(self, context):
        layout = self.layout
        obj = context.object

        if obj:  # Only draw if an object is selected
            # Scale Object
            row = layout.row()
            row.label(text="Scale Object", icon='OBJECT_DATA')
            row = layout.row()
            row.prop(obj, "scale")
            # Change Location
            row = layout.row()
            row.label(text="Change Location", icon='OBJECT_ORIGIN')
            row = layout.row()
            row.prop(obj, "location")
            # Rotate Object
            row = layout.row()
            row.label(text="Rotate Object", icon='GESTURE_ROTATE')
            row = layout.row()
            row.prop(obj, "rotation_euler")
        else:
            layout.label(text="No object selected", icon="ERROR")

class Panel3(bpy.types.Panel):
    bl_label = "Modifiers"
    bl_idname = "PT_Panel3"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Quickify'
    
    def draw(self, context):
        layout = self.layout
        # Subdivision
        row = layout.row()
        row.label(text="Add Subdivision", icon='MOD_SUBSURF')
        row = layout.row()
        row.operator("object.modifier_add", text="Subdivision").type = 'SUBSURF'
        # Shade smooth
        row = layout.row()
        row.label(text="Shade Smooth", icon='MOD_SMOOTH')
        row = layout.row()
        row.operator("object.shade_smooth", text="Shade Smooth")
        # Array
        row = layout.row()
        row.label(text="Add Array", icon='MOD_ARRAY')
        row = layout.row()
        row.operator("object.modifier_add", text="Array").type = 'ARRAY'
        # Bevel
        row = layout.row()
        row.label(text="Add Bevel", icon='MOD_BEVEL')
        row = layout.row()
        row.operator("object.modifier_add", text="Bevel").type = 'BEVEL' 
        # Solidify
        row = layout.row()
        row.label(text="Add Solidify", icon='MOD_SOLIDIFY')
        row = layout.row()
        row.operator("object.modifier_add", text="Solidify").type = 'SOLIDIFY'
        # Applying All Modifiers
        row = layout.row()
        row.label(text="Apply Modifiers")
        row = layout.row()
        row.operator("object.apply_all_modifiers", text="Apply Modifiers")

class Panel4(bpy.types.Panel):
    bl_label = "Material"
    bl_idname = "PT_Panel4"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Quickify'
    
    def draw(self, context):
        layout = self.layout
        obj = context.object

        if obj and obj.type == "MESH":
            row = layout.row()
            row.label(text="Add a new material", icon='MATERIAL')
            row = layout.row()
            row.operator("material.new", text="New Material")
        else:
            layout.label(text="No mesh selected", icon="ERROR")

def register():
    bpy.utils.register_class(OBJECT_OT_apply_all_modifiers)
    bpy.utils.register_class(Panel)
    bpy.utils.register_class(Panel2)
    bpy.utils.register_class(Panel3)
    bpy.utils.register_class(Panel4)

def unregister():
    bpy.utils.unregister_class(Panel4)
    bpy.utils.unregister_class(Panel3)
    bpy.utils.unregister_class(Panel2)
    bpy.utils.unregister_class(Panel)
    bpy.utils.unregister_class(OBJECT_OT_apply_all_modifiers)

if __name__ == "__main__":
    register()