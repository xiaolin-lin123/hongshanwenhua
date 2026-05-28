from flask import jsonify
from py2neo import Graph, Node, NodeMatcher, Relationship


class neo4j_db():
    '''neo4j的操作'''

    def __init__(self):
        self.graph = Graph(
            host="localhost",  # neo4j 搭载服务器的ip地址，ifconfig可获取到
            port=7687,  # neo4j 服务器监听的端口号
            user="neo4j",  # 数据库user name，如果没有更改过，应该是neo4j
            password="010206")

    def get_kg_new(self, entity):
        conditions = []
        if entity:
            conditions.append(f"n.name =~ '.*{entity}.*'")

        where_clause = " AND ".join(conditions)
        where_clause = f"WHERE {where_clause}" if where_clause else ""
        sql = f"""
            MATCH p=(n)-[r]-(m)
            {where_clause}
            RETURN nodes(p) AS nodes, relationships(p) AS rels limit 2000
            """
        result = self.graph.run(sql).data()
        nodes = []
        lines = []
        id_list = []

        if result:
            for record in result:
                for node in record['nodes']:
                    node_id = node.identity
                    if node_id not in id_list:
                        node_data = {
                            'id': node_id,
                            'name': node['name'],
                            'type': list(node.labels)[0] if node.labels else ''
                        }
                        for prop in node:
                            node_data[prop] = node[prop]
                        id_list.append(node_id)
                        nodes.append(node_data)

                for rel in record['rels']:
                    lines.append({
                        'from': rel.start_node.identity,
                        'to': rel.end_node.identity,
                        'text': type(rel).__name__
                    })

        json_data = {'nodes': nodes, 'lines': lines}
        return json_data

    def find_node_page(self, current, limit, name_query):
        # 计算分页参数
        skip = (current - 1) * limit
        # 构建Cypher查询
        match_clause = "MATCH (n)"
        where_clause = f"WHERE n.name CONTAINS '{name_query}'" if name_query else ""
        return_clause = "RETURN id(n), labels(n), n.name"
        order_by_clause = "ORDER BY n.name"
        skip_limit_clause = f"SKIP {skip} LIMIT {limit}"
        query = " ".join([match_clause, where_clause, return_clause, order_by_clause, skip_limit_clause])
        # 执行查询
        results = self.graph.run(query).data()
        # 获取总节点数（用于分页）
        count_query = f"MATCH (n) {where_clause} RETURN count(DISTINCT n)"
        total_count = self.graph.run(count_query).evaluate() or 0
        # 返回结果
        nodes = []
        for record in results:
            node_id = record['id(n)']
            node_labels = record['labels(n)']
            node_name = record['n.name'] if 'n.name' in record else None
            nodes.append({
                "id": node_id,
                "type": node_labels[0],
                "name": node_name
            })

        return {
            "total": total_count,
            "records": nodes
        }

    def find_related_node_page(self, current, limit, node_id):
        # 计算分页参数
        skip = (current - 1) * limit
        # 构建Cypher查询
        match_clause = f"MATCH (n)-[r]-(related)"
        where_clause = f"WHERE id(n)={node_id}"
        return_clause = "RETURN related, type(r)"
        skip_limit_clause = f"SKIP {skip} LIMIT {limit}"
        query = " ".join([match_clause, where_clause, return_clause, skip_limit_clause])
        # 执行查询
        results = self.graph.run(query).data()
        # 获取总节点数（用于分页）
        count_query = f"MATCH (n)-[r]-(related) {where_clause} RETURN count(related)"
        total_count = self.graph.run(count_query).evaluate() or 0
        # 返回结果
        nodes = []
        for record in results:
            nodes.append({
                "id": record['related'].identity,
                "type": list(record['related'].labels)[0],
                "rel_name": record['type(r)'],
                "name": record['related'].get('name', '')
            })

        return {
            "total": total_count,
            "records": nodes
        }

    # 创建节点
    def create_node(self, label, name):
        node = Node(label, name=name)
        self.graph.create(node)
        """
        关联节点
        relationship = Relationship(person1, "friend", person2)
        graph.create(relationship)
        """
        return node

    # 查询节点
    def get_node(self, label, node_id):
        # 使用 Cypher 查询系统生成的节点 ID
        query = f"""
                MATCH (n:{label})
                WHERE id(n) = $node_id
                RETURN n
                """
        result = self.graph.run(query, node_id=node_id).data()  # 参数化查询
        if result:
            return result[0]["n"]  # 返回查询到的节点
        return None

    # 更新节点
    def update_node(self, label, node_id, properties):
        """
        根据节点的 id 和 label，更新节点的属性。
        :param node_id: 节点的 Neo4j 内部 ID
        :param label: 节点的标签
        :param properties: 前端传入的 dict 数据，表示需要更新的属性
        """
        try:
            # 确保 properties 是一个字典
            if not isinstance(properties, dict):
                return jsonify({
                    "code": 500,
                    "msg": "参数异常"
                })
            # 构造 Cypher 查询
            query = f"""
            MATCH (n:{label})
            WHERE id(n) = $node_id
            SET n += $properties
            RETURN n
            """

            properties.pop("id", None)  # 删除 "age" 属性
            properties.pop("type", None)  # 删除 "age" 属性

            # 执行查询并返回结果
            result = self.graph.run(query, node_id=node_id, properties=properties).data()
            if result:
                return jsonify({
                    "code": 200
                })
            else:
                return jsonify({
                    "code": 500,
                    "msg": "未找到指定的节点，更新失败。"
                })
        except Exception as e:
            return jsonify({
                "code": 500,
                "msg": f"更新节点时发生错误：{str(e)}"
            })

    # 删除节点
    def delete_node(self, label, node_id):
        sql = f'MATCH (n:`{label}`) where id(n)={node_id} RETURN n'
        result = self.graph.run(sql).data()
        if result:
            # 从字典中提取节点对象
            node = result[0]['n']
            self.graph.delete(node)

    def get_nodes(self, exclude_id):
        sql = f'MATCH (n) where id(n) <> {exclude_id} RETURN n'
        results = self.graph.run(sql).data()
        nodes = []
        if results:
            for record in results:
                node = record['n']
                nodes.append({
                    "id": node.identity,
                    "type": list(node.labels)[0],
                    "name": node.get('name', '')
                })
        return nodes

    def add_relation(self, source_id, target_id, rel_name):
        """
        新增关系
        """
        # 使用 NodeMatcher 查找节点
        matcher = NodeMatcher(self.graph)
        node1 = matcher.get(source_id)
        node2 = matcher.get(target_id)
        # 检查节点是否存在
        if not node1:
            return jsonify({
                "code": 500,
                "msg": f"节点 1 (ID: {source_id}) 不存在"
            })
        if not node2:
            return jsonify({
                "code": 500,
                "msg": f"节点 2 (ID: {target_id}) 不存在"
            })

        # 创建关系
        relationship = Relationship(node1, rel_name, node2)
        self.graph.create(relationship)
        return jsonify({
            "code": 200,
        })

    def del_relation(self, source_id, target_id, rel_name):
        """
       删除关系
       :param source_id: 起始节点的唯一标识
       :param target_id: 目标节点的唯一标识
       :param rel_name: 关系名称
       """
        query = f"""
               MATCH (source)-[r:{rel_name}]->(target)
               WHERE id(source) = $source_id AND id(target) = $target_id
               DELETE r
               """
        self.graph.run(query, source_id=source_id, target_id=target_id)
