<template>
  <div style="display: flex; width: 100%;">
    <div :style="styles" class="graph-wrapper" style="flex: 1; display: flex;">
      <!-- 标签区域 -->
      <div class="tags-container">
        <lay-tag v-for="(value, key) in typeMapping" :key="key" :color="value.color" class="type-tag">
          {{ key }}({{ value.count }})
        </lay-tag>
      </div>

      <!-- 图谱区域 -->
      <div class="graph-container">
        <RelationGraph
          ref="graphRef"
          :options="graphOptions"
          @node-click="onNodeClick"
          class="relation-graph"
        >
          <!-- 圆形节点模板 -->
          <template #node="{node}">
            <div class="node-wrapper">
              <!-- 圆形节点主体 -->
              <div
                class="node-body"
                :style="{
                  backgroundColor: node.color,
                  width: `${node.width}px`,
                  height: `${node.height}px`,
                  borderRadius: '50%', /* 关键：设置为圆形 */
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center'
                }"
              >
                <!-- 节点内部文字（可选） -->
                <div class="node-inner-text">
                  {{ node.text.substring(0, 10) }}
                </div>
              </div>

              <!-- 节点下方完整文字 -->
<!--              <lay-tooltip :content="node.text">-->
<!--                <div class="node-text">-->
<!--                  {{ node.text }}-->
<!--                </div>-->
<!--              </lay-tooltip>-->
            </div>
          </template>
        </RelationGraph>
      </div>
    </div>

    <!-- 抽屉部分保持不变 -->
    <lay-layer :title="false" :closeBtn="false" type="drawer" area="600px" v-model="visible">
      <div class="global-setup" style="padding: 24px">
        <div style="display: flex;align-items: center">
          <div style="font-size: 16px;font-weight: bold" :style="'color:' + selectNode.color">
            {{ selectNode.name }}
          </div>
          <lay-tag style="margin-left: 20px">
            &nbsp;{{ selectNode.type }}
          </lay-tag>
        </div>
        <lay-line style="margin: 20px 0"></lay-line>
        <div v-for="(value, key) in selectNode" :key="key">
          <div style="display: flex;align-items: flex-start;margin-top: 20px" v-if="!['id', 'name', 'type', 'color','images'].includes(key)">
            <div style="width: 100px;">
              <lay-tag color="#57c7e3">{{ key === 'content' ? '内容' : key }}</lay-tag>
            </div>
            <div style="margin-left: 20px;white-space: pre-line;">
              {{ value }}
            </div>
          </div>
        </div>
      </div>
    </lay-layer>
  </div>
</template>

<script setup lang="ts">
// 脚本部分保持不变，确保节点宽高一致
import {onMounted, reactive, ref, watch} from "vue";
import RelationGraph, {RelationGraphComponent, RGOptions} from 'relation-graph-vue3';

interface NodeData {
  id: string | number;
  name: string;
  type: string;
  [key: string]: any;
}

interface LineData {
  from: string | number;
  to: string | number;
  [key: string]: any;
}

interface NodeStyle {
  width: number;
  height: number; // 确保宽高一致以形成正圆形
  color: string;
}

interface TypeMapItem {
  color: string;
  count: number;
}

const props = defineProps({
  data: {
    type: Object as () => {
      nodes?: NodeData[];
      lines?: LineData[];
    },
    default() {
      return { nodes: [], lines: [] };
    },
  },
  styles: {
    type: Object,
    default() {
      return {};
    },
  },
});

const visible = ref(false);
// 确保节点宽高一致，形成正圆形
const nodeProperties: NodeStyle[] = [
  { width: 80, height: 80, color: 'rgba(35,234,54,0.85)' },
  { width: 80, height: 80, color: 'rgba(87,199,227,0.83)' },
  { width: 80, height: 80, color: 'rgba(205,236,113,0.84)' },
  { width: 80, height: 80, color: 'rgba(255,94,175,0.85)' },
  { width: 80, height: 80, color: 'rgba(76,142,218,0.82)' },
  { width: 80, height: 80, color: 'rgba(255,165,118,0.85)' },
  { width: 80, height: 80, color: 'rgba(255,201,25,0.81)' },
  { width: 80, height: 80, color: 'rgba(255,157,0,0.93)' },
  { width: 80, height: 80, color: 'rgba(208,0,255,0.85)' },
  { width: 80, height: 80, color: 'rgba(142,195,255,0.93)' },
  { width: 80, height: 80, color: 'rgba(255,136,154,0.94)' },
  { width: 80, height: 80, color: 'rgba(75,255,198,0.89)' }
];

const typeMapping = ref<Record<string, TypeMapItem>>({});
const graphOptions: RGOptions = {
  debug: false,
  defaultNodeBorderWidth: 0,
  defaultNodeColor: 'rgba(75,246,201,0.84)',
  defaultLineColor: 'rgb(108,108,108)',
  defaultLineShape: 5,
  defaultLineWidth: 3,
  allowSwitchLineShape: true,
  allowSwitchJunctionPoint: true,
  isMoveByParentNode: false,
  layouts: [
    {
      label: 'Auto Layout',
      layoutName: 'force',
      layoutClassName: 'seeks-layout-force'
    }
  ],
  defaultJunctionPoint: 'border',
  allowShowMiniToolBar: false,
  width: '100%',
  height: '100%'
};

const graphRef = ref<RelationGraphComponent>();
const datasource = reactive<{
  nodes: Array<{
    id: string;
    text: string;
    width: number;
    height: number;
    color: string;
    data: NodeData;
  }>;
  lines: Array<{
    from: string;
    to: string;
    [key: string]: any;
  }>;
}>({
  nodes: [],
  lines: []
});

const selectNode = ref<any>({});
selectNode.value = {};

const onNodeClick = (nodeObject: any) => {
  selectNode.value = {
    id: nodeObject.id,
    color: nodeObject.color,
    ...nodeObject.data
  };
  visible.value = true;
};

const setGraphData = async (data: { nodes?: NodeData[], lines?: LineData[] }) => {
  datasource.nodes = [];
  datasource.lines = [];
  typeMapping.value = {};

  if (!data.nodes || data.nodes.length === 0) return;

  let index = 0;
  const colorMapping: Record<string, NodeStyle> = {};

  data.nodes.forEach(item => {
    if (typeMapping.value[item.type]) {
      typeMapping.value[item.type].count += 1;
    } else {
      const styleIndex = index % nodeProperties.length;
      typeMapping.value[item.type] = {
        color: nodeProperties[styleIndex].color,
        count: 1
      };
      colorMapping[item.type] = nodeProperties[styleIndex];
      index++;
    }
  });

  data.nodes.forEach(item => {
    const style = colorMapping[item.type];
    if (style) {
      datasource.nodes.push({
        id: String(item.id),
        text: item.name,
        width: style.width,
        height: style.height,
        color: style.color,
        data: { ...item }
      });
    }
  });

  if (data.lines) {
    data.lines.forEach(line => {
      const lineStyle = {
        ...line,
        from: String(line.from),
        to: String(line.to),
      };

      if (!datasource.lines.some(item =>
        item.from === lineStyle.from && item.to === lineStyle.to
      )) {
        datasource.lines.push(lineStyle);
      }
    });
  }

  if (graphRef.value) {
    const graphInstance = graphRef.value!.getInstance();
    await graphInstance.setJsonData(datasource).then(() => {
      graphInstance.moveToCenter();
      graphInstance.zoomToFit();
    });
  }
};

onMounted(() => {
  watch(() => props.data, (newData) => {
    setTimeout(() => setGraphData(newData), 100);
  }, { immediate: true });
});
</script>

<style scoped>
.tags-container {
  display: flex;
  flex-direction: column;
  padding: 10px;
  gap: 10px;
  min-width: 120px;
  max-height: 600px;
  overflow-y: auto;
}

.type-tag {
  margin: 0 !important;
  white-space: nowrap;
}

.graph-container {
  width: 100%;
  height: 600px;
  min-height: 600px;
  background-color: rgba(255, 255, 255, 0);
  padding: 20px;
  border-radius: 6px;
  box-sizing: border-box;
  overflow: hidden;
}

/* 圆形节点样式 */
.node-body {
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
  transition: all 0.3s ease;
  border: 2px solid white; /* 白色边框增强圆形效果 */
}

/* 节点悬停效果 */
.node-body:hover {
  transform: scale(1.1);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
}

.node-inner-text {
  color: #fffdfd;
  font-weight: bold;
  text-align: center;
  font-size: 10px;
}

.node-wrapper {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.node-text {
  color: rgba(62, 62, 62, 0.8);
  position: relative;
  top: 10px;
  text-align: center;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  width: 160px;
}

::v-deep .relation-graph {
  width: 100% !important;
  height: 100% !important;
  background: transparent !important;
}

::v-deep .seeks-relation-graph,
::v-deep .seeks-graph-canvas,
::v-deep .seeks-layout-force {
  width: 100% !important;
  height: 100% !important;
  background: transparent !important;
}
</style>
